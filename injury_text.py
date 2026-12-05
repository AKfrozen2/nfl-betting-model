"""Readable injury from an ESPN injury-list entry: 'left hamstring strain', 'ankle sprain', 'rest'. Standard library only."""

VAGUE = {"", "not specified", "other", "undisclosed"}


def describe(inj):
    """inj = one entry of ESPN's injuries feed. '' when ESPN gives no detail."""
    d = (inj or {}).get("details") or {}
    kind = str(d.get("type") or "").strip()
    detail = str(d.get("detail") or "").strip()
    side = str(d.get("side") or "").strip()
    if kind.lower() in VAGUE:
        return ""
    parts = [side] if side.lower() not in VAGUE and side.lower() != kind.lower() else []
    parts.append(kind)
    if detail.lower() not in VAGUE and detail.lower() != kind.lower():
        parts.append(detail)
    return " ".join(parts).lower()


def with_injury(status, injury):
    """'hamstring strain · Out', or just the status when there's no detail."""
    return f"{injury} · {status}" if injury else status
