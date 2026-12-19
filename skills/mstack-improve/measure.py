#!/usr/bin/env python3
"""Mechanical mstack measures from Claude Code transcripts.

Prints one JSON object: a summary, then one entry per mstack session.
Output holds private details (paths, message text). Never commit it.
"""
import argparse
import datetime as dt
import glob
import json
import os
import statistics

# Heuristics, checked against T3 Code transcripts. The agent reviews the texts anyway.
SYSTEM_PREFIXES = ("[T3 Code:", "<task-notification", "<local-command", "Name this chat", "The thread you lau", "Delegated task")


def delegated(first):
    """A session started by another agent: its brief names a parent."""
    return "parent" in first[:400].lower()


def ts(d):
    return dt.datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00"))


def rows(path):
    with open(path) as f:
        for line in f:
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def tokens_by_model(paths):
    out = {}
    for p in paths:
        for d in rows(p):
            m = d.get("message") or {}
            if d.get("type") == "assistant" and m.get("usage"):
                u = m["usage"]
                n = u.get("output_tokens", 0) + u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
                out[m.get("model", "?")] = out.get(m.get("model", "?"), 0) + n
    return out


def session(path):
    ds = [d for d in rows(path) if "timestamp" in d]
    if not ds:
        return None
    is_mstack = False
    humans, manual, compactions, last_text, assistant_ts = [], [], 0, "", []
    for d in ds:
        m = d.get("message") or {}
        c = m.get("content")
        if d.get("type") == "system" and d.get("subtype") == "compact_boundary":
            compactions += 1
        elif d.get("type") == "assistant" and isinstance(c, list):
            assistant_ts.append(ts(d))
            for b in c:
                if b.get("type") == "tool_use" and b.get("name") == "Skill" and str(b["input"].get("skill", "")).startswith("mstack"):
                    is_mstack = True
                if b.get("type") == "text" and b.get("text", "").strip():
                    last_text = b["text"]
        elif d.get("type") == "user" and isinstance(c, str) and not d.get("isMeta") and not d.get("isCompactSummary"):
            if c.startswith(SYSTEM_PREFIXES):
                continue
            if "<command-name>/mstack" in c:
                is_mstack = True
                name = c.split("<command-name>/", 1)[1].split("<", 1)[0]
                if name != "mstack":
                    manual.append(name)
            humans.append({"t": ts(d), "text": c[:400]})
    if not is_mstack or not humans:
        return None
    # Unattended run: from each human message to the last assistant event before the next one.
    bounds = [h["t"] for h in humans] + [dt.datetime.max.replace(tzinfo=dt.timezone.utc)]
    runs = []
    for a, b in zip(bounds, bounds[1:]):
        inside = [t for t in assistant_ts if a <= t < b]
        runs.append((max(inside) - a).total_seconds() / 60 if inside else 0)
    is_delegated = delegated(humans[0]["text"])
    sub = glob.glob(os.path.join(path[:-6], "subagents", "*.jsonl"))
    return {
        "session": os.path.basename(path)[:-6],
        "project": os.path.basename(os.path.dirname(path)),
        "start": ds[0]["timestamp"],
        "delegated": is_delegated,
        "messages": len(humans),
        "texts": [h["text"] for h in humans],
        "manual_skills": [] if is_delegated else manual,
        "compactions": compactions,
        "longest_unattended_min": round(max(runs), 1),
        "report_words": len(last_text.split()),
        "tokens": tokens_by_model([path] + sub),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default=(dt.date.today() - dt.timedelta(days=7)).isoformat(), help="YYYY-MM-DD, default 7 days ago")
    ap.add_argument("--dir", default=os.path.expanduser("~/.claude/projects"))
    ap.add_argument("--strong", default="opus", help="substring of strong-tier model ids")
    a = ap.parse_args()
    since = dt.datetime.fromisoformat(a.since).timestamp()
    paths = [p for p in glob.glob(os.path.join(a.dir, "*", "*.jsonl")) if os.path.getmtime(p) >= since]
    ss = sorted((s for s in map(session, paths) if s), key=lambda s: s["start"])
    ss = [s for s in ss if s["start"] >= a.since]
    tok = {}
    for s in ss:
        for k, v in s["tokens"].items():
            tok[k] = tok.get(k, 0) + v
    total = sum(tok.values()) or 1
    entry = os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "mstack", "SKILL.md")
    med = lambda xs: statistics.median(xs) if xs else 0
    top = [s for s in ss if not s["delegated"]]
    print(json.dumps({
        "summary": {
            "since": a.since,
            "sessions": len(ss),
            "root_sessions": len(top),
            "median_human_messages_per_root_session": med([s["messages"] for s in top]),
            "compactions_per_session": round(sum(s["compactions"] for s in ss) / (len(ss) or 1), 2),
            "strong_token_share": round(sum(v for k, v in tok.items() if a.strong in k) / total, 3),
            "manual_skill_invocations": sum(len(s["manual_skills"]) for s in ss),
            "median_longest_unattended_min": med([s["longest_unattended_min"] for s in ss]),
            "median_report_words": med([s["report_words"] for s in ss]),
            "entrypoint_lines": sum(1 for _ in open(entry)),
        },
        "sessions": ss,
    }, indent=1, default=str))


if __name__ == "__main__":
    main()
