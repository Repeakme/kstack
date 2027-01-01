"""List what the person typed or chose in this project's Claude Code chats, oldest first,
each with the question, the options or the end of the message they were answering.

Usage: python gather.py [--project PATH] [--since "YYYY-MM-DD" or "YYYY-MM-DDTHH:MM"] [--until TIME] [--out FILE] [--count] [--no-context]
Reads only this one project's chats. Uses no network. Writes nothing unless --out is given.
"""
import argparse
import json
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

NOT_TYPED = (
    "<task-notification", "<command-", "<local-command", "<bash-", "<side-sessions", "<ci-monitor",
    "<cross-session", "<agent-message", "[Request interrupted", "Caveat:", "Another Claude session sent",
    "This session is being continued", "[SYSTEM NOTIFICATION", "Something went wrong while you were working",
    "I hit my usage limit while", "Tool loaded.",
)
STRIP = re.compile(
    r"<system-reminder\b.*?</system-reminder[^>]*>|<pasted_content\b.*?</pasted_content[^>]*>", re.S
)
SECRETS = [
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "[email]"),
    (re.compile(r"\b(?:sk-|ghp_|gho_|github_pat_|xox[abprs]-|AKIA|AIza)[\w-]{8,}"), "[key]"),
    (re.compile(r"(?i)\b(password|passcode|token|secret|api[ _-]?key)\b(\s*(?:is|:|=)\s*)\S+"), r"\1\2[hidden]"),
    (re.compile(r"(?<!\w)\+?\d[\d ().-]{8,}\d(?!\w)"), "[number]"),
]
LIMIT = 15000
CONTEXT = 350
VOICE_NOTE = re.compile(r"^Spoken on a voice call, by a caller who may not know of the latest messages above:\s*")
ASKS = (b'"AskUserQuestion"', b"__wrap_up")


def clean(text):
    text = VOICE_NOTE.sub("", STRIP.sub("", text).strip())
    if not text or text.startswith(NOT_TYPED):
        return ""
    for pattern, replacement in SECRETS:
        text = pattern.sub(replacement, text)
    return text if len(text) <= LIMIT else f"{text[: LIMIT * 2 // 3]}\n[middle left out]\n{text[-LIMIT // 3 :]}"


def queued(entry):
    """Messages sent while Claude was still working are saved as attachments, not as user entries."""
    note = entry.get("attachment")
    if entry.get("isSidechain") or not isinstance(note, dict) or note.get("type") != "queued_command":
        return
    origin = note.get("origin")
    if note.get("isMeta") or not isinstance(origin, dict) or origin.get("kind") != "human":
        return
    prompt = note.get("prompt")
    if isinstance(prompt, str):
        yield "typed", clean(prompt), True
        return
    for block in prompt or []:
        if isinstance(block, dict) and block.get("type") == "text":
            yield "typed", clean(block.get("text", "")), True


def typed(entry):
    if entry.get("type") == "attachment":
        yield from queued(entry)
        return
    if entry.get("type") != "user" or entry.get("isSidechain") or entry.get("isMeta") or entry.get("isCompactSummary"):
        return
    origin = entry.get("origin")
    if isinstance(origin, dict) and origin.get("kind") not in (None, "human"):
        return
    sure = isinstance(origin, dict) or entry.get("promptSource") != "sdk"
    content = (entry.get("message") or {}).get("content")
    if isinstance(content, str):
        yield "typed", clean(content), sure
        return
    for block in content or []:
        if block.get("type") == "text":
            yield "typed", clean(block.get("text", "")), sure
        elif block.get("type") == "tool_result":
            body = block.get("content")
            if isinstance(body, list):
                body = " ".join(part.get("text", "") for part in body if isinstance(part, dict))
            if isinstance(body, str) and re.match(r"(Your questions have been answered|User has answered)", body):
                yield "chose", clean(body), True


def short(text):
    """The end of a message matters most: that's where the question or offer is."""
    text = re.sub(r"\s+", " ", clean(text))
    return text if len(text) <= CONTEXT else "..." + text[-CONTEXT:]


def blocks(line):
    try:
        content = (json.loads(line.decode("utf-8", "replace")).get("message") or {}).get("content")
    except (ValueError, AttributeError):
        return []
    return [block for block in content if isinstance(block, dict)] if isinstance(content, list) else []


def offered(line):
    """The question and every option it gave, so a pick also shows what was passed over."""
    for block in blocks(line):
        asked = block.get("input")
        if block.get("type") != "tool_use" or not isinstance(asked, dict):
            continue
        if block.get("name") == "AskUserQuestion":
            parts = [
                f"{q.get('question', '')} ({' | '.join(str(o.get('label', '')) for o in q.get('options') or [] if isinstance(o, dict))})"
                for q in asked.get("questions") or [] if isinstance(q, dict)
            ]
            return clean(" ".join(parts))
        if str(block.get("name", "")).endswith("__wrap_up") and asked.get("ask"):
            actions = asked.get("actions")
            labels = [str(a.get("label") or a.get("action") or "") for a in actions if isinstance(a, dict)] if isinstance(actions, list) else []
            return clean(f"{asked['ask']} ({' | '.join(labels)})")
    return ""


def said(line):
    return short(" ".join(block.get("text", "") for block in blocks(line) if block.get("type") == "text"))


def read(path, since, until):
    """Every message the person sent in one chat, as (when, kind, text, sure, labelled, what they were answering)."""
    rows = []
    ask = words = None
    with open(path, "rb") as lines:
        for line in lines:
            if b'"isSidechain":true' in line[:400]:
                continue
            if b'"type":"assistant"' in line:
                if b'"tool_use"' in line and any(name in line for name in ASKS):
                    ask = line
                if b'"type":"text"' in line:
                    words = line
                continue
            if b'"user"' not in line and b'"queued_command"' not in line:
                continue
            try:
                entry = json.loads(line.decode("utf-8", "replace"))
            except ValueError:
                continue
            when = str(entry.get("timestamp", ""))[:16]
            if when[: len(since)] < since or (len(since) > 10 and when == since):
                continue
            if until and when[: len(until)] > until:
                continue
            for kind, text, sure in typed(entry):
                if text:
                    rows.append((when, kind, text, sure, sure and isinstance(entry.get("origin"), dict), (ask, words)))
                    ask = words = None
    return [(w, k, t, s, l, (offered(a) if a else "", said(b) if b else "")) for w, k, t, s, l, (a, b) in rows]


def last_written(path):
    return datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).strftime("%Y-%m-%dT%H:%M")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--project", default=os.getcwd())
    parser.add_argument("--since", default="")
    parser.add_argument("--until", default="")
    parser.add_argument("--out")
    parser.add_argument("--no-context", action="store_true")
    parser.add_argument("--count", action="store_true")
    options = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    home = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    slug = re.sub(r"[^A-Za-z0-9]", "-", str(Path(options.project).resolve()))
    folder = next((d for d in (home / "projects").glob("*") if d.name.lower() == slug.lower()), None)
    if not folder:
        print(f"No saved chats found for {options.project}")
        return

    since, until = (value.strip().replace(" ", "T").rstrip("Z")[:16] for value in (options.since, options.until))
    found = {}
    # Biggest chats first, a few at a time. A chat last written before --since holds nothing new.
    chats = [p for p in folder.glob("*.jsonl") if last_written(p) >= since]
    chats.sort(key=lambda p: -p.stat().st_size)
    with ProcessPoolExecutor(max(1, min(6, (os.cpu_count() or 2) // 2))) as pool:
        for chat in pool.map(read, chats, [since] * len(chats), [until] * len(chats)):
            for when, kind, text, sure, labelled, context in chat:
                known = found.get((when, text))
                if known is None or (not any(known[3]) and any(context)):
                    found[(when, text)] = (kind, sure, labelled, context)
    any_labelled = any(labelled for _, _, labelled, _ in found.values())
    rows = sorted(
        (when, kind, text, context)
        for (when, text), (kind, sure, _, context) in found.items() if sure or not any_labelled
    )
    if not rows:
        print("Chats found, but no messages in that time.")
        return
    summary = f"{len(rows)} messages, {rows[0][0]}Z to {rows[-1][0]}Z"
    if options.count:
        print(summary)
        return
    report = summary + "\n"
    for when, kind, text, (ask, words) in rows:
        report += f"\n[{when}Z {kind}]\n"
        if not options.no_context:
            report += f"(asked: {ask})\n" if ask else f"(answering: {words})\n" if words else ""
        report += f"{text}\n"
    if options.out:
        Path(options.out).write_text(report, encoding="utf-8")
        print(summary, "->", options.out)
    else:
        print(report)


if __name__ == "__main__":
    main()
