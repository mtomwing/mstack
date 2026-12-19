#!/usr/bin/env python3
"""Mechanical mstack measures from thread rows (see SKILL.md, Collect).

Usage: summarize.py rows.jsonl --strong <model>[,<model>...]
Prints JSON: the summary, then each mstack root thread's human messages for labelling.
Input and output hold private text. Never commit them.
"""
import argparse
import datetime as dt
import json
import os
import statistics


def at(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def uses_mstack(t):
    return any(m["text"].lstrip().startswith("/mstack") or "**Anchor" in m["text"] for m in t["messages"])


def unattended_min(msgs):
    """Longest stretch without the human: from the thread's start or a human message
    to the last message before the next human message."""
    best, start, last = 0.0, None, None
    for m in msgs + [{"by": "user", "at": None}]:
        if m["by"] == "user":
            if start and last:
                best = max(best, (at(last) - at(start)).total_seconds() / 60)
            start, last = m["at"], None
        elif start is None:
            start = m["at"]
        else:
            last = m["at"]
    return round(best, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rows")
    ap.add_argument("--strong", required=True, help="strong-tier model ids from the profile, comma-separated")
    a = ap.parse_args()
    strong = set(a.strong.split(","))
    threads = [json.loads(l) for l in open(a.rows) if l.strip()]
    ts = [t for t in threads if uses_mstack(t)]
    roots = [t for t in ts if t["created_by"] == "user"]
    human = {t["thread"]: [m for m in t["messages"] if m["by"] == "user"] for t in roots}
    finals = [next((m for m in reversed(t["messages"]) if m["by"] == "assistant"), None) for t in ts]
    med = lambda xs: round(statistics.median(xs), 1) if xs else 0
    entry = os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "mstack", "SKILL.md")
    print(json.dumps({
        "summary": {
            "threads": len(ts),
            "root_threads": len(roots),
            "delegated_threads": len(ts) - len(roots),
            "median_human_messages_per_root": med([len(h) for h in human.values()]),
            "manual_skill_invocations": sum(m["text"].lstrip().startswith("/mstack-") for h in human.values() for m in h),
            "strong_thread_share": round(sum(t["model"] in strong for t in ts) / (len(ts) or 1), 3),
            "median_longest_unattended_min": med([unattended_min(t["messages"]) for t in ts]),
            "median_report_words": med([f["words"] for f in finals if f]),
            "entrypoint_lines": sum(1 for _ in open(entry)),
        },
        "to_label": [
            {"thread": t["thread"], "link": t.get("link"), "human_messages": [m["text"] for m in human[t["thread"]][1:]]}
            for t in roots if len(human[t["thread"]]) > 1
        ],
    }, indent=1))


if __name__ == "__main__":
    main()
