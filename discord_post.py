"""Post a report (markdown) to Discord as one card per section.
Usage: DISCORD_WEBHOOK_URL=... python3 discord_post.py reports/props_this_week.md [color_hex]
Standard library only. Set DRY_RUN=1 to print the payloads instead of sending."""
import json, os, re, sys, time, urllib.request

COLORS = {"parlay": 0x10B981, "picks": 0x1F6FEB, "props": 0x8250DF, "moves": 0xD29922, "nba": 0xF97316,
          "nfl_results": 0x2DA44E, "nba_results": 0xBF3989, "lines": 0x0EA5E9, "nhl": 0x64748B}


def tables_to_code(md):
    """Discord embeds don't render markdown tables; show them as aligned monospace blocks instead."""
    out, block = [], []
    def flush():
        if not block: return
        rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in block
                if not re.fullmatch(r"\|?[\s:|-]+\|?", r.strip())]
        w = [max(len(r[i]) if i < len(r) else 0 for r in rows) for i in range(max(map(len, rows)))]
        out.extend(["```", *["  ".join(c.ljust(w[i]) for i, c in enumerate(r)).rstrip() for r in rows], "```"])
        block.clear()
    for ln in md.splitlines():
        if ln.strip().startswith("|"): block.append(ln)
        else: flush(); out.append(ln)
    flush()
    return "\n".join(out)


def chunks(text, n=3900):
    """Split a long section on line boundaries so nothing gets cut off."""
    parts, cur = [], ""
    for ln in text.splitlines(keepends=True):
        if len(cur) + len(ln) > n and cur: parts.append(cur.rstrip()); cur = ""
        cur += ln
    if cur.strip() or not parts: parts.append(cur.rstrip())
    return parts


def sections(md):
    md = re.sub(r"</?(details|summary)[^>]*>", "", md)
    lines = md.splitlines()
    title = lines[0].lstrip("# ").strip() if lines else "Report"
    head, secs, cur = [], [], None
    for ln in lines[1:]:
        if ln.startswith("## "):
            cur = {"title": ln[3:].strip(), "body": []}; secs.append(cur)
        elif cur is None:
            head.append(ln)
        else:
            cur["body"].append(ln.rstrip())
    for s in secs:
        s["body"] = re.sub(r"\n{3,}", "\n\n", "\n".join(s["body"]).strip())
    return title, "\n".join(head).strip(), secs


def payloads(md, color):
    title, sub, secs = sections(tables_to_code(md))
    msgs, embeds, size = [], [], 0
    first = {"content": f"**{title}**\n{sub}"[:2000]}
    cards = []
    for s in secs:
        for i, part in enumerate(chunks(s["body"] or "_none_")):
            cards.append({"title": (s["title"] + (" (cont.)" if i else ""))[:256], "description": part[:4096], "color": color})
    for e in cards:
        n = len(e["title"]) + len(e["description"])
        if embeds and (len(embeds) == 10 or size + n > 5800):
            msgs.append({"embeds": embeds}); embeds, size = [], 0
        embeds.append(e); size += n
    if embeds: msgs.append({"embeds": embeds})
    if msgs: msgs[0] = {**first, **msgs[0]}
    else: msgs = [first]
    return msgs


def send(url, payload):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "User-Agent": "nfl-betting-model"})
    for attempt in range(3):
        try:
            urllib.request.urlopen(req, timeout=20); return
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(float(json.loads(e.read() or b"{}").get("retry_after", 2))); continue
            raise


if __name__ == "__main__":
    path = sys.argv[1]
    kind = os.environ.get("DISCORD_KIND") or (
        "nhl" if "nhl" in path else "nba" if "nba" in path else ("props" if "props" in path else ("moves" if "line_moves" in path else "picks")))
    msgs = payloads(open(path).read(), COLORS[kind])
    url = os.environ.get("DISCORD_WEBHOOK_URL", "")
    if os.environ.get("DRY_RUN"):
        for m in msgs:
            print(len(m.get("content", "")), [(e["title"], len(e["description"])) for e in m.get("embeds", [])])
        sys.exit(0)
    if not url:
        print("DISCORD_WEBHOOK_URL not set; skipping Discord."); sys.exit(0)
    for m in msgs:
        send(url, m); time.sleep(1)
    print(f"Posted {len(msgs)} Discord message(s).")
