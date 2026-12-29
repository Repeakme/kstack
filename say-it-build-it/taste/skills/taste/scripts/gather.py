"""List only what the person typed or chose in this project's Claude Code chats, oldest first.

Usage: python gather.py [--project PATH] [--since "YYYY-MM-DD" or "YYYY-MM-DDTHH:MM"] [--out FILE] [--count]
Reads only this one project's chats. Uses no network. Writes nothing unless --out is given.
"""
import argparse
import json
import os
import re
import sys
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


def clean(text):
    text = STRIP.sub("", text).strip()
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


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--project", default=os.getcwd())
    parser.add_argument("--since", default="")
    parser.add_argument("--out")
    parser.add_argument("--count", action="store_true")
    options = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    home = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    slug = re.sub(r"[^A-Za-z0-9]", "-", str(Path(options.project).resolve()))
    folder = next((d for d in (home / "projects").glob("*") if d.name.lower() == slug.lower()), None)
    if not folder:
        print(f"No saved chats found for {options.project}")
        return

    since = options.since.strip().replace(" ", "T").rstrip("Z")[:16]
    found = {}
    labelled = False
    for path in folder.glob("*.jsonl"):
        with open(path, "rb") as lines:
            for line in lines:
                if (b'"user"' not in line and b'"queued_command"' not in line) or b'"isSidechain":true' in line[:400]:
                    continue
                try:
                    entry = json.loads(line.decode("utf-8", "replace"))
                except ValueError:
                    continue
                when = str(entry.get("timestamp", ""))[:16]
                if when[: len(since)] < since or (len(since) > 10 and when == since):
                    continue
                for kind, text, sure in typed(entry):
                    labelled = labelled or (sure and isinstance(entry.get("origin"), dict))
                    if text:
                        found.setdefault((when, text), (kind, sure))

    rows = sorted(
        (when, kind, text) for (when, text), (kind, sure) in found.items() if sure or not labelled
    )
    if not rows:
        print("Chats found, but no messages in that time.")
        return
    summary = f"{len(rows)} messages, {rows[0][0]}Z to {rows[-1][0]}Z"
    if options.count:
        print(summary)
        return
    report = summary + "\n" + "".join(f"\n[{when}Z {kind}]\n{text}\n" for when, kind, text in rows)
    if options.out:
        Path(options.out).write_text(report, encoding="utf-8")
        print(summary, "->", options.out)
    else:
        print(report)


if __name__ == "__main__":
    main()
