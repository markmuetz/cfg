#!/usr/bin/env python3
"""Recent Claude Code sessions for one project folder, under every local config dir.

Usage: last_sessions.py [-n N] [PROJECT_DIR]   (default: the current folder, last 5 sessions)

Looks in ~/.claude/projects and ~/.claude-work/projects (whichever exist). Reads only.
"""
import argparse, glob, json, os, re

STRIP = re.compile(r"<(system-reminder|command-[a-z-]+|local-command-[a-z-]+|bash-[a-z-]+)[^>]*>.*?</\1>", re.S)


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return " ".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
    return ""


def clean(s):
    s = STRIP.sub("", s or "")
    s = re.sub(r"<pasted_content[^>]*>.*?</pasted_content[^>]*>", "[pasted text]", s, flags=re.S)
    return re.sub(r"\s+", " ", s).strip()


def summarise(path):
    title, first, last, prompts, first_p, last_p, reply = None, None, None, 0, "", "", ""
    for line in open(path, errors="replace"):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        t = d.get("type")
        if t == "ai-title":
            title = d.get("aiTitle") or title
        elif t == "custom-title":
            title = d.get("customTitle") or d.get("title") or title
        if t not in ("user", "assistant") or d.get("isSidechain") or d.get("isMeta"):
            continue
        ts = d.get("timestamp") or ""
        first, last = first or ts, ts or last
        txt = clean(text_of((d.get("message") or {}).get("content")))
        if not txt:
            continue
        if t == "user":
            prompts += 1
            first_p, last_p = first_p or txt, txt
        else:
            reply = txt
    return title, first, last, prompts, first_p, last_p, reply


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project", nargs="?", default=os.getcwd())
    ap.add_argument("-n", type=int, default=5)
    a = ap.parse_args()
    key = re.sub(r"[^A-Za-z0-9]", "-", os.path.abspath(os.path.expanduser(a.project)))
    files = []
    for cfg in ("~/.claude", "~/.claude-work"):
        d = os.path.join(os.path.expanduser(cfg), "projects", key)
        files += [(os.path.getmtime(f), cfg, f) for f in glob.glob(os.path.join(d, "*.jsonl"))]
    if not files:
        print(f"No sessions found for {a.project} (looked for projects/{key})")
        return
    for _, cfg, f in sorted(files, reverse=True)[: a.n]:
        title, first, last, n, fp, lp, rp = summarise(f)
        if not n:
            continue
        acct = {"~/.claude": "default/home", "~/.claude-work": "work"}[cfg]
        print(f"== {title or '(untitled)'}  [{acct}]  {first[:16]} -> {last[:16]}  ({n} prompts)")
        print(f"   first: {fp[:300]}")
        if lp != fp:
            print(f"   last:  {lp[:300]}")
        print(f"   reply: ...{rp[-400:]}\n")


if __name__ == "__main__":
    main()
