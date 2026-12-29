import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED_FILES = [
    "LICENSE",
    "README.md",
    "README.zh-CN.md",
    "SECURITY.md",
    "CHANGELOG.md",
    os.path.join("assets", "logo.svg"),
]
EXPECTED_SKILLS = ["getapi-pricing", "getapi-image", "getapi-video"]
REQUIRED_HEADINGS = [
    "## When to Use",
    "## Prerequisites",
    "## Workflow",
    "## Examples",
    "## Limitations",
]
ARROWS = ["\u2192", "\u2190", "\u2191", "\u2193", "\u2197", "\u2198", "\u2199", "\u2196"]
BANNED = ["\u6d77\u5916", "\u56fd\u5185", "\u8d60\u91d1", "\u672c\u91d1", "\u8bb8\u613f\u6c60", "\u74e6\u4f26\u897f\u4e9a", "utm_source", "utm_medium", "utm_campaign"]
PRICE_RE = re.compile(r"\$\d+(?:\.\d+)?|\b\d+%\s*(?:off|discount)\b|save\s+\d+%", re.I)


def main() -> int:
    errors: list[str] = []

    for rel in EXPECTED_FILES:
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path) or os.path.getsize(path) == 0:
            errors.append(f"MISSING_FILE: {rel}")

    for skill in EXPECTED_SKILLS:
        path = os.path.join(ROOT, "skills", skill, "SKILL.md")
        if not os.path.isfile(path):
            errors.append(f"MISSING_SKILL: {skill}")
            continue
        txt = open(path, encoding="utf-8").read()
        parts = txt.split("---", 2)
        if len(parts) < 3:
            errors.append(f"MISSING_FRONTMATTER: {skill}")
            continue
        fm = parts[1]
        nm = re.search(r"^name:\s*(.+)$", fm, re.M)
        dm = re.search(r"^description:\s*(.+)$", fm, re.M)
        if not nm or nm.group(1).strip() != skill:
            errors.append(f"NAME_MISMATCH: {skill} -> {nm.group(1).strip() if nm else None}")
        if not dm or len(dm.group(1).strip()) == 0 or len(dm.group(1).strip()) >= 200:
            errors.append(f"DESCRIPTION_INVALID: {skill}")
        for h in REQUIRED_HEADINGS:
            if h not in txt:
                errors.append(f"MISSING_HEADING: {skill} -> {h}")

    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", "scripts")]
        for fn in filenames:
            if not fn.endswith((".md", ".yml", ".yaml")):
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT)
            txt = open(full, encoding="utf-8").read()
            for a in ARROWS:
                if a in txt:
                    errors.append(f"UNICODE_ARROW: {rel} contains {repr(a)}")
            for b in BANNED:
                if b.lower() in txt.lower():
                    errors.append(f"BANNED_TERM: {rel} contains {b}")
            hits = PRICE_RE.findall(txt)
            if hits:
                errors.append(f"HARDCODED_PRICE: {rel} contains {hits}")

    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: validated {len(EXPECTED_SKILLS)} skills and bilingual repository docs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
