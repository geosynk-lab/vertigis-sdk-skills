"""Icon ID check (web only): every iconId / DynamicIcon src must name an icon that exists.

An icon ID is a plain string looked up in the runtime icon registry, so TypeScript never checks it and a wrong
one surfaces only when the app runs. Built-in IDs are the kebab-case names of the folders in
node_modules/@vertigis/web/ui/icons (Map -> map, MapPin -> map-pin); the library's own registerIcon({ id })
calls add to them. A project whose icon set is not installed (or a single-file run) is skipped: no set, no
verdict. `.vertigis-rules.json` "iconSet" points at another folder.
"""
from __future__ import annotations

import re
from pathlib import Path

from engine import Context

RULE_IDS = {"ICON_ID_UNKNOWN"}

_ID = r"[\"']([A-Za-z0-9][\w-]*)[\"']"
ICON_USES = [
    re.compile(rf"\biconId\s*:\s*{_ID}"),
    re.compile(rf"<DynamicIcon\b[^>]*?\bsrc\s*=\s*\{{?\s*{_ID}"),
]
REGISTER_ICON = re.compile(r"\bregisterIcon\s*\(\s*\{[^}]*?\bid\s*:\s*" + _ID, re.S)


def kebab(folder: str) -> str:
    return re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", folder).lower()


def installed_icon_ids(root: Path | None, icon_set: str) -> set[str] | None:
    """Built-in icon IDs from the icon-set folder, or None when it is not there."""
    folder = root / icon_set if root else None
    if folder is None or not folder.is_dir():
        return None
    return {kebab(p.name) for p in folder.iterdir() if p.is_dir() and p.name[:1].isupper()}


def check_icons(ctx: Context) -> None:
    if ctx.sdk != "web":
        return
    known = installed_icon_ids(ctx.root, ctx.config.get("iconSet") or "node_modules/@vertigis/web/ui/icons")
    if known is None:
        return
    sources = [src for src in ctx.files if src.kind in ("ts", "tsx") and not src.is_test]
    known |= {m.group(1) for src in sources for m in REGISTER_ICON.finditer(src.code)}
    for src in sources:
        for pattern in ICON_USES:
            for m in pattern.finditer(src.code):
                if m.group(1) not in known:
                    ctx.add("ICON_ID_UNKNOWN", src, m.start(1),
                            f'"{m.group(1)}" is not an installed or registered icon ID')


CHECKS = [check_icons]
