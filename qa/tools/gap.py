#!/usr/bin/env python3
"""Leaderboard gap calculator for make.fun QA (榜单差距分析师).

Usage: gap.py <slug> [--submission <submission_id>] [--repo <repo_name>]
Reads the make.fun API key from ~/.makefun/credentials internally and passes
it to curl via a mode-600 temp config. The key is never printed.
Output: one JSON object with prize-line / top-1 / our scores and gaps.
Read-only: only GET requests.
"""
import json, os, subprocess, sys, tempfile

BASE = "https://make.fun"

def load_key():
    creds = json.load(open(os.path.expanduser("~/.makefun/credentials")))
    return creds["keys"]["https://make.fun"]["key"]

def get(path, key):
    fd, cfg = tempfile.mkstemp(); os.chmod(cfg, 0o600)
    try:
        with os.fdopen(fd, "w") as f:
            f.write('header = "x-api-key: ' + key + '"\n')
        out = subprocess.run(["curl", "-sS", "-K", cfg, "-w", "\n%{http_code}", BASE + path],
                             capture_output=True, text=True, timeout=180)
        body, _, code = out.stdout.rpartition("\n")
        status = int(code) if code.strip().isdigit() else 0
        try:
            data = json.loads(body) if body.strip() else {}
        except Exception:
            data = {}
        return status, data
    finally:
        os.unlink(cfg)

def main():
    slug = sys.argv[1]
    sub_id = None; repo = None
    args = sys.argv[2:]
    for i, a in enumerate(args):
        if a == "--submission" and i + 1 < len(args): sub_id = args[i + 1]
        if a == "--repo" and i + 1 < len(args): repo = args[i + 1]
    key = load_key()
    out = {"slug": slug}

    st, comp = get(f"/api/competitions/{slug}", key)
    out["comp_http"] = st
    out["paid_places"] = comp.get("paidPlaces")
    out["prize_bands"] = comp.get("prizeBandsNow") or comp.get("prizeBands")
    out["submission_count"] = comp.get("submissionCount")
    out["deadline"] = comp.get("deadline")
    out["status"] = comp.get("status")
    out["accepting"] = comp.get("acceptingSubmissions")

    stq, q = get(f"/api/competitions/{slug}/quota", key)
    qd = q.get("data") or q
    out["quota"] = {"http": stq, "entries_made": qd.get("entries_made"),
                    "entries_kept": qd.get("entries_kept"), "can_submit": qd.get("can_submit")}

    stl, lb = get(f"/api/competitions/{slug}/leaderboard", key)
    data = lb.get("data") or lb
    out["leaderboard_http"] = stl
    rows = data.get("entries") or []
    rank_key = data.get("rank_key")
    out["rank_key"] = rank_key
    out["phase"] = (data.get("phase") or {}).get("key")
    out["field"] = len(rows)

    def score(r):
        v = (r.get("values") or {}).get(rank_key)
        if isinstance(v, (int, float)):
            return v
        if isinstance(v, str):
            try:
                return float(v)
            except ValueError:
                return None
        return None

    def metrics(r):
        # bars-replay rows carry extra metrics (final_btc, drawdown_ppm, trades…)
        v = r.get("values") or {}
        extra = {k: x for k, x in v.items() if k != rank_key}
        return extra or None

    ours = None
    for r in rows:
        if sub_id and r.get("submission_id") == sub_id: ours = r; break
        if repo and repo in (r.get("repo_url") or ""): ours = r; break
    if ours is None:
        mine = [r for r in rows if r.get("handle") == "lucky25muse"]
        if mine: ours = min(mine, key=lambda r: r.get("rank") or 10**9)
        out["our_match"] = "handle_best" if mine else "none"
    else:
        out["our_match"] = "submission" if sub_id else "repo"

    paid = out["paid_places"]
    if rows and score(rows[0]) is not None:
        out["top1"] = {"rank": rows[0].get("rank"), "score": score(rows[0]),
                       "handle": rows[0].get("handle"), "title": (rows[0].get("title") or "")[:80],
                       "metrics": metrics(rows[0])}
    if paid and rows:
        line = None
        for r in rows:
            if r.get("prize_rank") == paid: line = r; break
        if line is None and len(rows) >= paid: line = rows[paid - 1]
        if line is not None:
            out["prize_line"] = {"prize_rank": paid, "rank": line.get("rank"),
                                 "score": score(line), "handle": line.get("handle"),
                                 "metrics": metrics(line)}
    if ours is not None:
        os_ = score(ours)
        out["ours"] = {"rank": ours.get("rank"), "prize_rank": ours.get("prize_rank"),
                       "score": os_, "submission_id": ours.get("submission_id"),
                       "metrics": metrics(ours),
                       "percentile_from_top": round(100.0 * (ours.get("rank") or 0) / max(len(rows), 1), 2)}
        pl = (out.get("prize_line") or {}).get("score")
        t1 = (out.get("top1") or {}).get("score")
        if os_ is not None and pl:
            out["gap_to_prize_line_pct"] = round(100.0 * (pl - os_) / pl, 2)
            out["needed_gain_pct"] = round(100.0 * (pl - os_) / os_, 2) if os_ else None
        if os_ is not None and t1:
            out["gap_to_top1_pct"] = round(100.0 * (t1 - os_) / t1, 2)
        out["in_prize_zone"] = bool(paid and (ours.get("prize_rank") or 10**9) <= paid)

    # Blind-round fallback / supplement
    strd, rd = get(f"/api/competitions/{slug}/rounds", key)
    rdata = rd.get("data") or rd
    br = rdata.get("blind_rounds")
    if br:
        out["blind_rounds"] = {"judged": br.get("judged"), "rounds": br.get("rounds"),
                               "ranked": br.get("ranked"), "board": br.get("board"),
                               "next_at": br.get("next_at")}
        traj = []
        for r in rdata.get("results") or []:
            for en in r.get("entries") or []:
                if sub_id and en.get("submission_id") == sub_id:
                    traj.append({"round": r.get("round"), "field": r.get("field"),
                                 "rank": en.get("rank"), "score": en.get("score")})
        if traj: out["our_round_trajectory"] = traj

    print(json.dumps(out, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
