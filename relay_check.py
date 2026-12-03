"""Re-handle line comments that never reached Discord.

GitHub occasionally never starts a run for an issue comment. lines.yml puts a 🚀 reaction on every comment it
delivers; this finds recent comments that should have been handled but have no 🚀 from the bot, and dispatches
lines.yml for each (which prices/relays, posts to Discord and marks it).

usage (needs GH_TOKEN and GITHUB_REPOSITORY): python relay_check.py [--dry-run]
"""
import json, os, subprocess, sys
from datetime import datetime, timedelta, timezone

LABELS = ("nba", "props", "picks")
LOOKBACK = timedelta(days=2)       # older comments are left alone
GRACE = timedelta(minutes=15)      # a normal run takes ~1 min; give slow queues time before calling it missed
NO_BOT, RELAY = "<!-- no-bot -->", "<!-- relay -->"


def gh(*args):
    return json.loads(subprocess.run(["gh", "api", *args], check=True, capture_output=True, text=True).stdout or "null")


def should_handle(comment, owner):
    """Same rule as lines.yml: the owner's comments, unless marked no-bot (relay comments always)."""
    body = comment.get("body") or ""
    return comment["user"]["login"] == owner and (NO_BOT not in body or RELAY in body)


def delivered(comment):
    """lines.yml adds 🚀 after a successful Discord post (a 🚀 added by hand to mark an old comment counts too)."""
    return bool(comment.get("reactions", {}).get("rocket"))


def missed(repo, now):
    owner = repo.split("/")[0]
    since = (now - LOOKBACK).strftime("%Y-%m-%dT%H:%M:%SZ")
    # state=all: a post can close (next day's opens) before a missed comment on it is noticed
    issues = {i["number"]: i for lab in LABELS
              for i in gh(f"repos/{repo}/issues?labels={lab}&state=all&since={since}&per_page=50")}
    out = []
    for n in sorted(issues):
        for c in gh(f"repos/{repo}/issues/{n}/comments?since={since}&per_page=100", "--paginate"):
            age = now - datetime.fromisoformat(c["created_at"].replace("Z", "+00:00"))
            if age < GRACE or age > LOOKBACK or not should_handle(c, owner):
                continue
            if not delivered(c):
                out.append((n, c["id"], c["created_at"]))
    return out


def main(dry_run=False):
    repo = os.environ["GITHUB_REPOSITORY"]
    todo = missed(repo, datetime.now(timezone.utc))
    print(f"{len(todo)} comment(s) never reached Discord")
    for issue, cid, created in todo:
        print(f"  issue #{issue} comment {cid} ({created})" + (" [dry run]" if dry_run else " -> re-running"))
        if not dry_run:
            subprocess.run(["gh", "api", "-X", "POST", f"repos/{repo}/actions/workflows/lines.yml/dispatches",
                            "-f", "ref=main", "-f", f"inputs[comment_id]={cid}"], check=True)


if __name__ == "__main__":
    main("--dry-run" in sys.argv)
