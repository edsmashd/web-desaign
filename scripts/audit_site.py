#!/usr/bin/env python3
"""Deterministic floor & anti-slop linter for websites and frontend codebases.

Zero external dependencies (Python 3 stdlib only). Checks HTML, CSS, SCSS,
JSX, TSX, Vue, Svelte, and Astro files against mechanically verifiable floor
rules from website-design-meta before browser verification.
"""

import argparse
import json
import os
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set

FRONTEND_EXTS: Set[str] = {
    ".html",
    ".htm",
    ".css",
    ".scss",
    ".jsx",
    ".tsx",
    ".vue",
    ".svelte",
    ".astro",
}
STYLE_EXTS: Set[str] = {".css", ".scss"}
MARKUP_EXTS: Set[str] = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}

DEFAULT_SKIP_DIRS: Set[str] = {
    ".git",
    "node_modules",
    ".next",
    "dist",
    "build",
    "out",
    ".nuxt",
    ".svelte-kit",
    ".astro",
    "__pycache__",
    ".venv",
    "venv",
}

TRANSITION_ALL_RE = re.compile(
    r"(?:\btransition\s*:\s*all\b|\btransition-all\b)", re.IGNORECASE
)
LAYOUT_TRANSITION_RE = re.compile(
    r"\btransition(?:-property)?\s*:[^;\n}]*\b(width|height|top|left|margin|padding)\b",
    re.IGNORECASE,
)
OUTLINE_NONE_CSS_RE = re.compile(r"\boutline\s*:\s*(?:none|0)\b", re.IGNORECASE)
OUTLINE_NONE_TW_RE = re.compile(r"\boutline-none\b")
FOCUS_RING_GUARD_RE = re.compile(
    r"(?:focus-visible:(?:outline|ring)|:focus-visible|box-shadow\s*:)", re.IGNORECASE
)
VIEWPORT_HAZARD_RE = re.compile(
    r"(?:\b100vw\b|\b100vh\b|\bw-screen\b|\bh-screen\b|\bmin-h-screen\b|"
    r"maximum-scale\s*=\s*1\b|user-scalable\s*=\s*no\b)",
    re.IGNORECASE,
)
ROOT_OVERFLOW_HIDDEN_RE = re.compile(
    r"(?:^|[\s,}])(?:html|body)\s*\{[^}]*overflow-x\s*:\s*hidden\b",
    re.IGNORECASE | re.DOTALL,
)
NEGATED_CSS_FN_RE = re.compile(r"(?<![A-Za-z0-9_])-(?:clamp|min|max)\s*\(", re.IGNORECASE)
HARDCODED_HEX_TW_RE = re.compile(
    r"\b(?:bg|text|border|ring|fill|stroke)-\[#[0-9a-fA-F]{3,8}\]"
)
HARDCODED_FONT_TW_RE = re.compile(
    r"\bfont-\[['\"]?(?:Inter|Roboto|Open[_ ]Sans|Lato|Poppins|Montserrat)['\"]?\]",
    re.IGNORECASE,
)
AI_SLOP_GRADIENT_TW_RE = re.compile(
    r"\bfrom-(?:purple|violet|indigo)-\d{2,3}\b[^\n\"'`]*\bto-(?:pink|fuchsia|purple|blue|cyan)-\d{2,3}\b",
    re.IGNORECASE,
)
GRADIENT_TEXT_RE = re.compile(
    r"(?:background-clip\s*:\s*text|bg-clip-text)", re.IGNORECASE
)
SIDE_STRIPE_CSS_RE = re.compile(
    r"\bborder-(?:left|right)(?:-width)?\s*:\s*(?:[3-9]|\d{2,})px\b", re.IGNORECASE
)
SIDE_STRIPE_TW_RE = re.compile(r"\bborder-[lr]-(?:4|8|\[[3-9]px\]|\[\d{2,}px\])\b")
EMOJI_RE = re.compile(
    r"[\U0001F300-\U0001FAFF\u2600-\u27BF]"
)
INTERACTIVE_OR_HEADING_TAG_RE = re.compile(
    r"<(button|a|nav|h[1-4])\b[^>]*>(.*?)</\1>", re.IGNORECASE | re.DOTALL
)
FAKE_NAMES_RE = re.compile(
    r"\b(?:John\s+Doe|Jane\s+Doe|Sarah\s+Chen|Sarah\s+Chan|Acme\s+Corp|Nexus\s+AI|SmartFlow)\b"
)
AI_BUZZWORDS_RE = re.compile(
    r"\b(?:delve|tapestry|elevate|seamless|effortless|unleash|cutting-edge|"
    r"next-generation|revolutionize|supercharge|world-class|best-in-class|"
    r"mission-critical|future-proof)\b",
    re.IGNORECASE,
)
MIDDLE_DOT_CHAIN_RE = re.compile(r"[^\s<>]\s+\u00b7\s+[^\s<>]+\s+\u00b7\s+[^\s<>]")
HTML_TAG_RE = re.compile(r"<html\b([^>]*)>", re.IGNORECASE)
IMG_TAG_RE = re.compile(r"<img\b([^>]*)>", re.IGNORECASE)
VIDEO_TAG_RE = re.compile(r"<video\b([^>]*)>", re.IGNORECASE)
CLICKABLE_DIV_RE = re.compile(
    r"<(?:div|span)\b[^>]*\b(?:onClick|onclick)\s*=", re.IGNORECASE
)
SVG_OPEN_RE = re.compile(r"<svg\b([^>]*)>(.*?)</svg>", re.IGNORECASE | re.DOTALL)
KEYFRAMES_OR_ANIM_RE = re.compile(r"(?:@keyframes\b|\banimation(?:-name)?\s*:)", re.IGNORECASE)
REDUCED_MOTION_RE = re.compile(r"prefers-reduced-motion", re.IGNORECASE)
DISPLAY_FONT_DECL_RE = re.compile(
    r"(?:--font-display|h1\s*\{[^}]*font-family)\s*:\s*[^;\n}]*\b(Inter|Roboto|Open\s+Sans|Lato|Poppins|Montserrat)\b",
    re.IGNORECASE,
)
HOVER_RULE_RE = re.compile(r":hover\b")
FOCUS_VISIBLE_RE = re.compile(r":focus-visible\b|focus-visible:")


@dataclass
class Finding:
    severity: str
    code: str
    path: str
    line: int
    message: str


def _line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def _strip_comments_preserve_lines(text: str) -> str:
    """Replace /* ... */ and <!-- ... --> comments with spaces/newlines to keep line numbers intact."""
    def _blank(match: re.Match[str]) -> str:
        return re.sub(r"[^\n]", " ", match.group(0))

    text = re.sub(r"/\*.*?\*/", _blank, text, flags=re.DOTALL)
    text = re.sub(r"<!--.*?-->", _blank, text, flags=re.DOTALL)
    return text


def _strip_style_and_script_preserve_lines(text: str) -> str:
    """Remove <script> and <style> bodies for visible-text copy checks while keeping line numbers."""
    def _blank(match: re.Match[str]) -> str:
        return re.sub(r"[^\n]", " ", match.group(0))

    return re.sub(
        r"<(script|style)\b[^>]*>.*?</\1>", _blank, text, flags=re.IGNORECASE | re.DOTALL
    )


def _collect_files(target: Path) -> List[Path]:
    if target.is_file():
        return [target] if target.suffix.lower() in FRONTEND_EXTS else []
    results: List[Path] = []
    for dirpath, dirnames, filenames in os.walk(target):
        dirnames[:] = sorted(d for d in dirnames if d not in DEFAULT_SKIP_DIRS)
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            if fpath.suffix.lower() in FRONTEND_EXTS:
                results.append(fpath)
    return results


def audit_files(files: Sequence[Path], root: Path, mode: str = "auto") -> Dict[str, Any]:
    findings: List[Finding] = []
    has_any_animation = False
    has_reduced_motion = False
    has_hover_rule = False
    has_focus_visible = False
    first_anim_loc: Optional[tuple[str, int]] = None
    first_hover_loc: Optional[tuple[str, int]] = None

    for fpath in files:
        try:
            raw = fpath.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        try:
            rel = fpath.resolve().relative_to(root.resolve()).as_posix()
        except ValueError:
            rel = fpath.name
        ext = fpath.suffix.lower()
        clean = _strip_comments_preserve_lines(raw)

        if REDUCED_MOTION_RE.search(clean):
            has_reduced_motion = True
        if FOCUS_VISIBLE_RE.search(clean):
            has_focus_visible = True
        anim_match = KEYFRAMES_OR_ANIM_RE.search(clean)
        if anim_match:
            has_any_animation = True
            if first_anim_loc is None:
                first_anim_loc = (rel, _line_number(clean, anim_match.start()))
        hover_match = HOVER_RULE_RE.search(clean)
        if hover_match and ext in STYLE_EXTS:
            has_hover_rule = True
            if first_hover_loc is None:
                first_hover_loc = (rel, _line_number(clean, hover_match.start()))

        # Universal checks across CSS & markup
        for m in TRANSITION_ALL_RE.finditer(clean):
            findings.append(
                Finding("ERROR", "TRANSITION_ALL", rel, _line_number(clean, m.start()),
                        "Avoid `transition: all` / `transition-all`; name exact composited properties.")
            )
        for m in LAYOUT_TRANSITION_RE.finditer(clean):
            findings.append(
                Finding("ERROR", "LAYOUT_ANIMATION", rel, _line_number(clean, m.start()),
                        f"Animating layout property `{m.group(1)}`; animate transform, opacity, filter, or clip-path.")
            )
        for m in VIEWPORT_HAZARD_RE.finditer(clean):
            findings.append(
                Finding("ERROR", "VIEWPORT_HAZARD", rel, _line_number(clean, m.start()),
                        f"Viewport hazard `{m.group(0)}`; use `100%`, `100dvh`/`min-h-dvh`, and never disable zoom.")
            )
        for m in ROOT_OVERFLOW_HIDDEN_RE.finditer(clean):
            findings.append(
                Finding("ERROR", "VIEWPORT_HAZARD", rel, _line_number(clean, m.start()),
                        "Use `overflow-x: clip` on html/body instead of `overflow-x: hidden` (breaks sticky).")
            )
        for m in NEGATED_CSS_FN_RE.finditer(clean):
            findings.append(
                Finding("ERROR", "NEGATED_CSS_FN", rel, _line_number(clean, m.start()),
                        f"Invalid CSS `{m.group(0)}...)`; write `calc(-1 * clamp(...))` instead.")
            )
        for m in HARDCODED_HEX_TW_RE.finditer(clean):
            findings.append(
                Finding("ERROR", "HARDCODED_HEX_UTILITY", rel, _line_number(clean, m.start()),
                        f"Hardcoded hex utility `{m.group(0)}`; bind colours through semantic tokens.")
            )
        for m in HARDCODED_FONT_TW_RE.finditer(clean):
            findings.append(
                Finding("ERROR", "HARDCODED_HEX_UTILITY", rel, _line_number(clean, m.start()),
                        f"Hardcoded convergence font utility `{m.group(0)}`; route fonts through theme tokens.")
            )
        for m in AI_SLOP_GRADIENT_TW_RE.finditer(clean):
            findings.append(
                Finding("ERROR", "AI_SLOP_GRADIENT", rel, _line_number(clean, m.start()),
                        "Banned AI purple/indigo-to-pink/blue/cyan gradient detected.")
            )
        for m in GRADIENT_TEXT_RE.finditer(clean):
            findings.append(
                Finding("ERROR", "AI_SLOP_GRADIENT", rel, _line_number(clean, m.start()),
                        "Gradient text (`background-clip: text` / `bg-clip-text`) is banned; use solid high-contrast ink.")
            )
        for m in SIDE_STRIPE_CSS_RE.finditer(clean):
            findings.append(
                Finding("ERROR", "DECORATIVE_SIDE_STRIPE", rel, _line_number(clean, m.start()),
                        f"Decorative side-stripe `{m.group(0)}`; use full hairline borders or subtle surface tint.")
            )
        for m in SIDE_STRIPE_TW_RE.finditer(clean):
            findings.append(
                Finding("ERROR", "DECORATIVE_SIDE_STRIPE", rel, _line_number(clean, m.start()),
                        f"Decorative side-stripe utility `{m.group(0)}`; use hairline borders or subtle surface tint.")
            )

        # Outline none checks (line-scoped guard check)
        for lineno, line in enumerate(clean.splitlines(), start=1):
            if OUTLINE_NONE_CSS_RE.search(line) and not FOCUS_RING_GUARD_RE.search(line):
                findings.append(
                    Finding("ERROR", "OUTLINE_NONE", rel, lineno,
                            "`outline: none/0` without a verified >= 3:1 `:focus-visible` replacement.")
                )
            elif OUTLINE_NONE_TW_RE.search(line) and not FOCUS_RING_GUARD_RE.search(line):
                findings.append(
                    Finding("ERROR", "OUTLINE_NONE", rel, lineno,
                            "`outline-none` without paired `focus-visible:outline-*` or `focus-visible:ring-*`.")
                )

        # Display font convergence check (respects Conflict C02)
        if mode in ("marketing", "auto"):
            for m in DISPLAY_FONT_DECL_RE.finditer(clean):
                sev = "ERROR" if mode == "marketing" else "WARNING"
                findings.append(
                    Finding(sev, "CONVERGENCE_DISPLAY_FONT", rel, _line_number(clean, m.start()),
                            f"Convergence display font `{m.group(1)}` on display/h1; choose a distinctive display face on greenfield marketing sites.")
                )

        # Markup & copy checks
        if ext in MARKUP_EXTS:
            visible = _strip_style_and_script_preserve_lines(clean)

            for m in HTML_TAG_RE.finditer(visible):
                if not re.search(r"\blang\s*=", m.group(1), re.IGNORECASE):
                    findings.append(
                        Finding("ERROR", "MISSING_A11Y_BASICS", rel, _line_number(visible, m.start()),
                                "`<html>` element is missing required `lang` attribute.")
                    )
            for m in IMG_TAG_RE.finditer(visible):
                if not re.search(r"\balt\s*=", m.group(1), re.IGNORECASE):
                    findings.append(
                        Finding("ERROR", "MISSING_A11Y_BASICS", rel, _line_number(visible, m.start()),
                                "`<img>` element is missing `alt` attribute (use `alt=\"\"` if decorative).")
                    )
            for m in VIDEO_TAG_RE.finditer(visible):
                attrs = m.group(1)
                if re.search(r"\bautoplay\b", attrs, re.IGNORECASE) and not re.search(
                    r"\bmuted\b", attrs, re.IGNORECASE
                ):
                    findings.append(
                        Finding("ERROR", "MISSING_A11Y_BASICS", rel, _line_number(visible, m.start()),
                                "Autoplaying `<video>` must include `muted`.")
                    )
            for m in CLICKABLE_DIV_RE.finditer(visible):
                findings.append(
                    Finding("ERROR", "MISSING_A11Y_BASICS", rel, _line_number(visible, m.start()),
                            "Clickable `<div>`/`<span>`; use native `<button>` for actions or `<a href>` for navigation.")
                )
            for m in SVG_OPEN_RE.finditer(visible):
                attrs, inner = m.group(1), m.group(2)
                is_hidden = bool(re.search(r'aria-hidden\s*=\s*["\']true["\']', attrs, re.IGNORECASE))
                has_label = bool(
                    re.search(r"\baria-label(?:ledby)?\s*=", attrs, re.IGNORECASE)
                    or re.search(r"<title\b", inner, re.IGNORECASE)
                )
                if not is_hidden and not has_label:
                    findings.append(
                        Finding("ERROR", "MISSING_A11Y_BASICS", rel, _line_number(visible, m.start()),
                                "`<svg>` needs `aria-hidden=\"true\"` (decorative) or `<title>` / `aria-label` (meaningful).")
                    )

            for m in INTERACTIVE_OR_HEADING_TAG_RE.finditer(visible):
                tag, body = m.group(1), m.group(2)
                if EMOJI_RE.search(body):
                    findings.append(
                        Finding("ERROR", "EMOJI_AS_ICON", rel, _line_number(visible, m.start()),
                                f"Emoji used inside `<{tag}>`; replace with a consistent vector SVG icon.")
                    )
                if tag.lower() in ("button", "a") and "\u2192" in body:
                    findings.append(
                        Finding("ERROR", "TEMPLATE_PUNCTUATION", rel, _line_number(visible, m.start()),
                                f"Glued arrow (U+2192) inside `<{tag}>`; remove decorative text arrows.")
                    )

            # Strip HTML tags for prose checks while preserving line count
            prose = re.sub(r"<[^>]+>", lambda x: re.sub(r"[^\n]", " ", x.group(0)), visible)
            for m in FAKE_NAMES_RE.finditer(prose):
                findings.append(
                    Finding("ERROR", "FAKE_DATA_SLOP", rel, _line_number(prose, m.start()),
                            f"Default-cast placeholder name `{m.group(0)}` detected; use verified real data.")
                )
            for m in AI_BUZZWORDS_RE.finditer(prose):
                findings.append(
                    Finding("ERROR", "FAKE_DATA_SLOP", rel, _line_number(prose, m.start()),
                            f"Banned AI copy buzzword `{m.group(0)}` detected; rewrite with concrete specifics.")
                )
            for m in MIDDLE_DOT_CHAIN_RE.finditer(prose):
                findings.append(
                    Finding("WARNING", "TEMPLATE_PUNCTUATION", rel, _line_number(prose, m.start()),
                            "Middle-dot metadata chain (`A · B · C`) detected; simplify layout instead.")
                )
            for lineno, line in enumerate(prose.splitlines(), start=1):
                if "\u2014" in line:
                    findings.append(
                        Finding("WARNING", "TEMPLATE_PUNCTUATION", rel, lineno,
                                "Em dash (U+2014) in UI/marketing copy; use commas, colons, periods, or parentheses.")
                    )

    if has_any_animation and not has_reduced_motion and first_anim_loc is not None:
        findings.append(
            Finding("ERROR", "REDUCED_MOTION_MISSING", first_anim_loc[0], first_anim_loc[1],
                    "CSS animations/keyframes found without any `@media (prefers-reduced-motion)` guard.")
        )
    if has_hover_rule and not has_focus_visible and first_hover_loc is not None:
        findings.append(
            Finding("WARNING", "MISSING_FOCUS_VISIBLE", first_hover_loc[0], first_hover_loc[1],
                    "Stylesheet defines `:hover` states with no `:focus-visible` rule found.")
        )

    errors = sum(1 for f in findings if f.severity == "ERROR")
    warnings = sum(1 for f in findings if f.severity == "WARNING")
    return {
        "root": root.as_posix(),
        "mode": mode,
        "files_scanned": len(files),
        "passed": errors == 0,
        "summary": {"error_count": errors, "warning_count": warnings},
        "findings": [asdict(f) for f in findings],
    }


def render_markdown(report: Dict[str, Any]) -> str:
    s = report["summary"]
    status = "PASS" if report["passed"] else "FAIL"
    lines = [
        f"# Website Floor Audit: {status}",
        "",
        f"- **Target:** `{report['root']}` (mode: `{report['mode']}`)",
        f"- **Files scanned:** {report['files_scanned']}",
        f"- **Errors:** {s['error_count']} | **Warnings:** {s['warning_count']}",
    ]
    if report["findings"]:
        lines.extend(["", "| Severity | Code | Location | Detail |", "|---|---|---|---|"])
        for f in report["findings"]:
            msg = f["message"].replace("|", "\\|")
            lines.append(f"| {f['severity']} | `{f['code']}` | `{f['path']}:{f['line']}` | {msg} |")
    else:
        lines.extend(["", "All deterministic website floor checks passed."])
    return "\n".join(lines)


def _paths_from_hook_stdin() -> List[Path]:
    raw = sys.stdin.read().strip()
    if not raw:
        return []
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return []
    tool_input = payload.get("tool_input") or payload
    candidates: List[str] = []
    for key in ("file_path", "path", "TargetFile"):
        val = tool_input.get(key)
        if isinstance(val, str):
            candidates.append(val)
    for key in ("file_paths", "paths"):
        vals = tool_input.get(key)
        if isinstance(vals, list):
            candidates.extend(v for v in vals if isinstance(v, str))
    return [Path(c) for c in candidates if Path(c).is_file() and Path(c).suffix.lower() in FRONTEND_EXTS]


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Deterministic website design floor & anti-slop linter.")
    parser.add_argument("target", nargs="?", default=".", help="File or directory to audit")
    parser.add_argument("--mode", choices=("auto", "marketing", "existing-repo"), default="auto")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on any ERROR finding")
    parser.add_argument("--fail-on-warnings", action="store_true", help="Also exit 1 on WARNING findings with --strict")
    parser.add_argument("--format", choices=("md", "json"), default="md")
    parser.add_argument("--hook-stdin", action="store_true", help="Read modified file paths from PostToolUse JSON stdin")
    args = parser.parse_args(argv)

    if args.hook_stdin:
        files = _paths_from_hook_stdin()
        if not files:
            return 0
        root = files[0].parent
    else:
        target = Path(args.target)
        if not target.exists():
            print(f"Error: target does not exist: {target}", file=sys.stderr)
            return 2
        root = target.parent if target.is_file() else target
        files = _collect_files(target)

    report = audit_files(files, root=root, mode=args.mode)
    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        print(render_markdown(report))

    if args.strict:
        if report["summary"]["error_count"] > 0:
            return 1
        if args.fail_on_warnings and report["summary"]["warning_count"] > 0:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
