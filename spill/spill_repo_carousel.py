#!/usr/bin/env python3
"""Spill-repo carousel: cover + one slide per repo + closing.

Reference-card layout (see spill.py / ANIME-DESIGN-SYSTEM.md): yellow
canvas, halftone, sparkles, white rounded cards, large anime
character panel in the right third over a cream curved shape, text
narrowed to the left two thirds, giant orange keyword, small real
logo tile bottom left. Driven by a JSON spec:
{"agent": "CLAUDE", "next": "Hermes", "date": "2026-10-20",
 "repos": [{"name": "owner/repo", "stars": "182RB",
            "desc": "...", "cocok": "..."}],
 "out_dir": "/abs/dir"}
Slides: 01 cover, 02..N+1 one per repo, last closing.

Repo slide format (locked 2026-10-27, revised same day per user feedback):
square 4096x4096, yellow canvas, small tilted SPILL stamp + logo-tile
lockup + repo counter header, large anime character panel in the
right third full bleed to the bottom edge (locked 31 Dec 2026, never
cut by the window, terminal, explanation card, or footer), all repo
content narrowed to the left column, then a browser-window mockup
whose body is the repo's real GitHub social card (og:image, fetched
live), a terminal panel with the install command, then the full
Indonesian explanation below the terminal, then COCOK BUAT, then the
footer (community line + page number). Cover, closing, and follow
slides keep the old design.

Repo slides enrich the spec via public GitHub endpoints at render time
(API repo data, languages, owner avatar, og:image, install command
from the README). Any enrichment failure degrades gracefully: spec
text, spec stars, a generic `npx skills add` install, the drawn card
instead of the og screenshot, no avatar, no language bar, never a
failed edition. A spec repo may also carry an explicit "install"
field which wins over README extraction.
"""
import io
import json
import os
import re
import sys
import urllib.error
import urllib.request
from urllib.parse import urlparse

from PIL import Image, ImageDraw, ImageFont, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spill import (CANVAS, CARD, DESC, GRY, INK, ORANGE, TEXT_LEFT,
                   TEXT_RIGHT, TEXT_W, X, base, character_panel, f,
                   fit_font, footer, halftone, logo_tile, mono,
                   orange_keyword, sparkles, wrap)

GHOST = "#f7d774"  # pale orange ghost numeral on the white card
UA = {"User-Agent": "peka-spill-carousel"}

POPPINS = "/home/hatch/workspace/sertiku-poster/fonts"
DEJAVU = "/usr/share/fonts/truetype/dejavu"


def _font(name, size):
    for path in (os.path.join(POPPINS, name),
                 os.path.join(DEJAVU, "DejaVuSans-Bold.ttf")):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def _mono(size, bold=False):
    return ImageFont.truetype(
        os.path.join(DEJAVU, "DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf"),
        size)


def _rounded_mask(size, radius):
    m = Image.new("L", size, 0)
    md = ImageDraw.Draw(m)
    md.rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], radius=radius, fill=255)
    return m


# ---------------------------------------------------------------- GitHub

def _get_json(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.load(resp)


def _get_text(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8", "replace")


def fmt_count(n):
    # GitHub-style abbreviation: 115336 -> "115k", 6700 -> "6.7k"
    if n >= 1_000_000:
        v = f"{n / 1_000_000:.1f}".rstrip("0").rstrip(".")
        return v + "M"
    if n >= 100_000:
        return f"{n // 1000}k"
    if n >= 1000:
        v = f"{n / 1000:.1f}".rstrip("0").rstrip(".")
        return v + "k"
    return str(n)


def _poppins_cmap():
    """Codepoints Poppins-SemiBold can actually render (og-card font).

    Fix 2026-11-14 (SPILL #25 defect): clean_desc kept CJK letters
    (category Lo), which Poppins cannot render, so the drawn og card
    showed tofu boxes for repos with a Chinese description.
    """
    try:
        from fontTools.ttLib import TTFont
        return TTFont(os.path.join(POPPINS, "Poppins-SemiBold.ttf")).getBestCmap()
    except Exception:
        return None


_POPPINS_CMAP = _poppins_cmap()


def clean_desc(text):
    """Drop emoji/symbols the slide fonts cannot render (tofu boxes),
    keep letters, numbers, punctuation, marks, spaces, math/currency.
    Also drops any char missing from the Poppins-SemiBold cmap (the
    og-card font), e.g. CJK ideographs, so the drawn card never shows
    tofu boxes for a non-Latin repo description."""
    import unicodedata
    out = []
    for c in text:
        cat = unicodedata.category(c)
        if cat[0] in "LNPM" or cat in ("Zs", "Sm", "Sc"):
            if _POPPINS_CMAP is not None and ord(c) > 32 and ord(c) not in _POPPINS_CMAP:
                continue
            out.append(c)
    return re.sub(r"\s+", " ", "".join(out)).strip()


def parse_spec_stars(s):
    m = re.match(r"(\d+)\s*RB", (s or "").upper())
    if m:
        return int(m.group(1)) * 1000
    # Plain numbers (sub-1000 star counts, e.g. "218") are valid too;
    # without this the API-failure fallback drew "0 Stars" for them.
    m = re.match(r"(\d+)$", (s or "").strip())
    return int(m.group(1)) if m else 0


LANG_COLORS = {
    "Go": (0, 173, 216), "JavaScript": (241, 224, 90), "TypeScript": (49, 120, 198),
    "Python": (53, 114, 165), "Rust": (222, 165, 132), "HTML": (227, 76, 38),
    "CSS": (86, 61, 124), "Shell": (137, 224, 81), "Ruby": (112, 21, 22),
    "Java": (176, 114, 25), "C++": (243, 75, 65), "C": (85, 85, 85),
    "PHP": (79, 93, 149), "Swift": (240, 81, 56), "Kotlin": (169, 123, 255),
    "Dockerfile": (56, 77, 84),
}

_PKG = r'"?[\w.@/:\-\[\]+]+"?'  # package / repo token, quotes + [extras] allowed
_FLAG = r'(?:--?[\w][\w.-]*(?:=\S+)?)'  # --flag or --flag=value
# Strict whole-command shapes, in the order a SPILL slide prefers them:
# skill-install routes first (npx skills add, plugin install), then the
# plain package-manager installs. A candidate must match one of these
# end to end, so prose that merely mentions an install verb can never
# be returned as the command.
_INSTALL_RES = [
    re.compile(rf"npx skills add {_PKG}(?: -g)?$"),
    re.compile(rf"(?:claude|codex|copilot|gemini)? ?/?plugin install {_PKG}(?: --marketplace {_PKG})?$"),
    re.compile(rf"uv tool install {_PKG}$"),
    re.compile(rf"pipx install {_PKG}$"),
    re.compile(rf"npm (?:install|i) -g {_PKG}$"),
    re.compile(rf"pip install {_PKG}(?: {_FLAG})*$"),
    re.compile(rf"go install {_PKG}@[\w.-]+$"),
    re.compile(rf"cargo install {_PKG}$"),
    re.compile(rf"brew install (?:--cask )?{_PKG}$"),
    re.compile(rf"(?:bunx|npx) {_PKG}@latest install(?: {_PKG}| {_FLAG})*$"),
]
_MARKETPLACE_RE = re.compile(
    rf"(?:claude|codex|copilot|gemini) plugin marketplace add {_PKG}$")


def _clean_candidate(raw):
    """Normalise one raw line / backtick span into a command candidate."""
    cmd = (raw or "").strip().strip("`").strip()
    cmd = re.sub(r"^\$\s*", "", cmd)          # "$ npx ..." prompt prefix
    cmd = re.sub(r"^>\s*", "", cmd)           # "> npx ..." quote prefix
    cmd = re.sub(r"\s+#.*$", "", cmd)         # trailing shell comment
    cmd = re.sub(r"\s+", " ", cmd).strip()
    return cmd


def _valid_install(cmd):
    """Return (rank, cmd) if cmd is exactly one install command, else None.

    Rank is the index into _INSTALL_RES, so skill-install routes
    (npx skills add, plugin install) beat plain package installs even
    when the README mentions the package install first.
    """
    if not cmd or len(cmd) > 120:
        return None
    if any(ch in cmd for ch in "[],(){}<>|&;→—"):
        return None
    for rank, rx in enumerate(_INSTALL_RES):
        if rx.fullmatch(cmd):
            return (rank, cmd)
    return None


def _scan_install_commands(text):
    """Yield (rank, is_marketplace, cmd) candidates, document order.

    Only two shapes count: a line that IS a command (after stripping a
    "$ "/"> " prefix) and an inline `code span` that is a command.
    A prose sentence that merely contains an install verb mid-sentence
    is never a candidate, however early in the README it appears.
    """
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            continue
        for raw in [stripped] + re.findall(r"`([^`]+)`", line):
            cmd = _clean_candidate(raw)
            if not cmd:
                continue
            valid = _valid_install(cmd)
            if valid:
                rank, cmd = valid
                yield (rank, False, cmd)
            elif _MARKETPLACE_RE.fullmatch(cmd):
                yield (len(_INSTALL_RES), True, cmd)


def readme_install(full):
    """Full install command from the repo README, never cut mid-command.

    Fix 2026-11-14 (SPILL #24 defect): the old code captured only the
    first token after the install verb, so flags between verb and
    package produced nonsense on the slide, e.g. `brew install --cask`
    (real: `brew install --cask stablyai/orca/orca`) and
    `npm install -g --allow-scripts=bun` (real: `... @bitkyc08/opencodex`),
    and a hard [:60] cut could chop a long command. Now the whole
    command line is captured (trailing shell comment stripped), and
    bunx/npx `<pkg>@latest install` is recognised, so repos whose
    README has no npx-skills/npm/pip/go/cargo/brew line no longer fall
    back to a wrong generic `npx skills add` command.

    Fix 2026-11-24 (SPILL #34 defect): the old code matched the install
    verb anywhere in the README and took the rest of that line, so a
    prose sentence mentioning the verb became the "command" on the
    slide, e.g. notebooklm-py returned
    `npx skills add` + "discovery, local `notebooklm skill install` ...",
    ARIS returned a whole `->`-chained sentence, and replica-skill
    returned `pip install.` from "Nothing to pip install.". Now only
    a line that IS a command, or an inline code span that is a command,
    counts, it must match a strict whole-command shape, skill-install
    routes win over plain package installs, and `marketplace add` is
    only a fallback when no install command exists, so an unparseable
    README returns None and the caller uses the generic fallback.
    """
    for branch in ("main", "master"):
        try:
            text = _get_text(f"https://raw.githubusercontent.com/{full}/{branch}/README.md")
        except Exception:
            continue
        fallback = None
        best = None
        for rank, is_marketplace, cmd in _scan_install_commands(text):
            if is_marketplace:
                if fallback is None:
                    fallback = cmd
            elif best is None or rank < best[0]:
                best = (rank, cmd)
        if best is not None:
            return best[1]
        if fallback:
            return fallback
    return None


_ENRICH = {}


def enrich(repo, fetch_og=True):
    """Live GitHub data for one spec repo, with graceful fallbacks."""
    full = repo["name"]
    if full in _ENRICH:
        return _ENRICH[full]
    out = {"en_desc": clean_desc(repo["desc"]),
           "stars": fmt_count(parse_spec_stars(repo.get("stars"))),
           "forks": fmt_count(int(repo["forks"])) if str(repo.get("forks") or "").isdigit() else None,
           "issues": fmt_count(int(repo["issues"])) if str(repo.get("issues") or "").isdigit() else None,
           "langs": [], "avatar": None, "og": None,
           "install": repo.get("install") or f"npx skills add {full} -g"}
    try:
        data = _get_json(f"https://api.github.com/repos/{full}")
        out["en_desc"] = clean_desc(data.get("description") or repo["desc"])
        out["stars"] = fmt_count(data.get("stargazers_count") or 0)
        out["forks"] = fmt_count(data.get("forks_count") or 0)
        out["issues"] = fmt_count(data.get("open_issues_count") or 0)
        try:
            langs = _get_json(f"https://api.github.com/repos/{full}/languages")
            total = sum(langs.values()) or 1
            top = sorted(langs.items(), key=lambda kv: -kv[1])[:4]
            out["langs"] = [(LANG_COLORS.get(k, (153, 153, 153)), v / total) for k, v in top]
        except Exception as exc:
            print(f"warn: languages failed for {full}: {exc}")
        avatar_url = (data.get("owner") or {}).get("avatar_url")
        if avatar_url:
            sep = "&" if "?" in avatar_url else "?"
            req = urllib.request.Request(avatar_url + sep + "s=560", headers=UA)
            with urllib.request.urlopen(req, timeout=15) as resp:
                out["avatar"] = Image.open(io.BytesIO(resp.read())).convert("RGB")
    except Exception as exc:
        print(f"warn: GitHub API failed for {full}: {exc} (fallbacks used)")
    try:
        if not fetch_og:
            raise RuntimeError("og fetch skipped by caller")
        req = urllib.request.Request(f"https://github.com/{full}", headers=UA)
        html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "replace")
        m = re.search(r'<meta property="og:image" content="([^"]+)"', html)
        if m and urlparse(m.group(1)).hostname == "opengraph.githubassets.com":
            ireq = urllib.request.Request(m.group(1), headers=UA)
            with urllib.request.urlopen(ireq, timeout=20) as resp:
                out["og"] = Image.open(io.BytesIO(resp.read())).convert("RGB")
            # best-effort day cache so the reel step reuses this shot
            # instead of re-downloading (opengraph rate-limits bursts)
            try:
                import datetime
                cdir = f"/tmp/spill-shots/{datetime.date.today().isoformat()}"
                os.makedirs(cdir, exist_ok=True)
                out["og"].save(os.path.join(cdir, full.replace("/", "-") + ".png"))
            except Exception:
                pass
        elif m:
            print(f"note: custom og image for {full}, drawn card used")
    except Exception as exc:
        print(f"warn: og image failed for {full}: {exc}")
    if not repo.get("install"):
        try:
            found = readme_install(full)
            if found:
                out["install"] = found
            else:
                print(f"warn: no install command in README for {full}, generic fallback used")
        except Exception as exc:
            print(f"warn: README fetch failed for {full}: {exc}")
    _ENRICH[full] = out
    return out


# ---------------------------------------------------------------- header

def repo_header(img, d, spec, idx):
    """Tilted SPILL stamp + lockup + counter in the left column.
    The full-bleed character panel is drawn by repo_slide first."""
    d = ImageDraw.Draw(img)
    spill_f = _font("Poppins-ExtraBold.ttf", 136)
    layer = Image.new("RGBA", (720, 340), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([12, 12, 708, 328], radius=56,
                         fill=(255, 255, 255, 255), outline=INK, width=12)
    ld.text((72, 72), "SPILL", font=spill_f, fill=INK)
    layer = layer.rotate(-3, expand=True, resample=Image.BICUBIC)
    img.paste(layer, (260, 220), layer)
    d = ImageDraw.Draw(img)
    # Small real logo lockup between stamp and character panel.
    logo_tile(img, 1080, 300, 150)
    d.text((1262, 300 + (150 - 72) // 2), "peka.ai.id",
           font=_font("Poppins-Bold.ttf", 72), fill=INK)
    d.text((308, 640), f"REPO {idx + 1:02d} DARI {len(spec['repos']):02d} // {spec['agent'].upper()}",
           font=_mono(84), fill=GRY)


# ---------------------------------------------------------------- slides

def github_card_image(repo, en):
    """GitHub-default-card-style image (2400x1200), drawn from API data.

    Used when a repo's og:image is a custom upload (repository-images
    host) instead of GitHub's own card, so every slide shows the same
    GitHub look: owner/repo, avatar, EN description, Stars/Forks/
    Issues, language bar at the bottom edge."""
    W, H = 2400, 1200
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    owner, name = repo["name"].split("/", 1)
    max_w = 1400
    size_o, size_n = 152, 220
    while size_o > 80:
        fo = _font("Poppins-SemiBold.ttf", size_o)
        fn = _font("Poppins-ExtraBold.ttf", size_n)
        if (d.textlength(owner + "/", font=fo) <= max_w
                and d.textlength(name, font=fn) <= max_w):
            break
        size_o -= 8
        size_n -= 8
    # Long names may still overflow past the loop floor: shrink to fit
    # instead of drawing under the avatar.
    if d.textlength(name, font=fn) > max_w:
        size_n = max(60, int(size_n * max_w / d.textlength(name, font=fn)))
        fn = _font("Poppins-ExtraBold.ttf", size_n)
    if d.textlength(owner + "/", font=fo) > max_w:
        size_o = max(60, int(size_o * max_w / d.textlength(owner + "/", font=fo)))
        fo = _font("Poppins-SemiBold.ttf", size_o)
    d.text((220, 180), owner + "/", font=fo, fill=(60, 60, 60))
    d.text((220, 180 + size_o + 28), name, font=fn, fill=INK)
    if en.get("avatar"):
        av = ImageOps.fit(en["avatar"], (480, 480))
        av.putalpha(_rounded_mask((480, 480), 48))
        img.paste(av, (1700, 180), av)
    f_desc = _font("Poppins-SemiBold.ttf", 80)
    desc_lines = wrap(d, en["en_desc"], f_desc, 1940)
    if len(desc_lines) > 2:
        desc_lines = desc_lines[:2]
        desc_lines[-1] = desc_lines[-1].rsplit(" ", 1)[0] + "…"
    y = 700
    for line in desc_lines:
        d.text((220, y), line, font=f_desc, fill=(85, 85, 85))
        y += 116
    f_num = _font("Poppins-Bold.ttf", 88)
    f_lbl = _font("Poppins-SemiBold.ttf", 56)
    stats = [("Stars", en["stars"]), ("Forks", en["forks"]), ("Issues", en["issues"])]
    y = 960
    for i, (lbl, val) in enumerate(stats):
        x = 220 + i * 600
        d.text((x, y), val if val else "–", font=f_num, fill=INK)
        d.text((x, y + 112), lbl, font=f_lbl, fill=(153, 153, 153))
    if en["langs"]:
        bx = 0
        for col, frac in en["langs"]:
            seg = int(2400 * frac)
            if seg <= 0:
                continue
            d.rectangle([bx, 1168, min(bx + seg - 1, 2399), 1199], fill=col)
            bx += seg
    return img


def cover(spec):
    agent = spec["agent"].upper()
    repos = spec["repos"]
    img, d = base(1, panel="full")
    total = len(repos) + 3
    ep = spec.get("episode")
    kick = f"SPILL REPO // HARI INI: {agent}"
    if ep:
        kick = f"SPILL REPO // EDISI #{int(ep):02d} // {agent}"
    kick_f = fit_font(d, kick, 24, X(TEXT_W), bold=False)
    d.text((X(TEXT_LEFT), X(170)), kick, font=kick_f, fill=GRY)
    # Headline + giant orange agent keyword in the left two thirds,
    # clear of the character panel in the right third.
    tf = fit_font(d, "REPO SKILL", 88, X(TEXT_W))
    d.text((X(TEXT_LEFT), X(212)), "REPO SKILL", font=tf, fill=INK)
    orange_keyword(d, X(TEXT_LEFT), X(318), agent, size=96)
    sub = f"{len(repos)} repo GitHub berisi skill siap pakai, dibedah satu satu."
    sy = 456
    for ln in wrap(d, sub, f(29, False), X(TEXT_W)):
        d.text((X(TEXT_LEFT), X(sy)), ln, font=f(29, False), fill=DESC)
        sy += 41
    gf = f(25)
    gt = "Geser, dibedah satu satu >>>"
    d.text((X(TEXT_RIGHT) - d.textlength(gt, font=gf), X(sy + 8)), gt,
           font=gf, fill=INK)
    # Repo list stays inside the text column; rows shrink when an
    # edition carries more than five repos so the list never reaches
    # the bottom-left logo lockup.
    cy = sy + 52
    step = min(68, (924 - cy) // max(1, len(repos)))
    card_h = step - 12
    for r in repos:
        d.rounded_rectangle([X(TEXT_LEFT), X(cy), X(TEXT_RIGHT), X(cy + card_h)],
                            radius=X(18), fill=CARD, outline=INK, width=X(4))
        sf = f(22)
        st = f"{r['stars']} STAR"
        st_w = d.textlength(st, font=sf)
        # Long repo names shrink so the name never collides with the
        # star label (fix 2026-11-15: EpicGames/unreal-engine-...-plugin).
        nsize = 25
        nf = f(nsize)
        while nsize > 14 and d.textlength(r["name"], font=nf) > X(TEXT_RIGHT - 24) - st_w - 24 - X(TEXT_LEFT + 24):
            nsize -= 1
            nf = f(nsize)
        ty = cy + (card_h - nsize) // 2 - 2
        d.text((X(TEXT_LEFT + 24), X(ty)), r["name"], font=nf, fill=INK)
        d.text((X(TEXT_RIGHT - 24) - st_w, X(cy + (card_h - 22) // 2 - 2)),
               st, font=sf, fill=ORANGE)
        cy += step
    footer(d, 1, total)
    return img


def repo_slide(spec, idx, repo):
    agent = spec["agent"].upper()
    total = len(spec["repos"]) + 3
    page = idx + 2
    en = enrich(repo)
    W = H = 4096
    MX = 308
    img = Image.new("RGB", (W, H), CANVAS)
    d = ImageDraw.Draw(img)
    halftone(d, W, H)
    sparkles(d, W, H)
    # Full-bleed character panel right third, behind everything;
    # window, terminal, explanation, and footer stay in the left
    # column (right edge X(TEXT_RIGHT)) so nothing cuts her.
    character_panel(img, "full")
    d = ImageDraw.Draw(img)
    repo_header(img, d, spec, idx)
    d = ImageDraw.Draw(img)

    # ---- browser-window mockup ----
    # Body is always the GitHub look: the repo's own default card when
    # GitHub serves one, else the drawn card from API data.
    WX, WY, WW = MX, 840, X(TEXT_RIGHT) - MX
    TITLE_H = 184
    body = en["og"] if en["og"] else github_card_image(repo, en)
    body = body.resize((WW, WW // 2), Image.LANCZOS)
    WH = TITLE_H + WW // 2
    win = Image.new("RGB", (WW, WH), (255, 255, 255))
    wd = ImageDraw.Draw(win)
    wd.rectangle([0, 0, WW - 1, TITLE_H - 1], fill=(0, 0, 0))
    for i, c in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
        wd.ellipse([96 + i * 120, 60, 96 + i * 120 + 72, 132], fill=c)
    # Shortlink printed on the slide (Threads no-link rule, 31 Okt 2026):
    # each repo slide carries its own s.peka.ai.id shortlink, right
    # aligned in the browser title bar, instead of a Threads comment.
    # Long repo names shrink so the name never overlaps the shortlink
    # (fix 2026-11-02: gemini-superpowers-antigravity collided with it).
    _short = (repo.get("shortlink") or "").replace("https://", "").replace("http://", "")
    if _short:
        _lf = _mono(72, bold=True)
        _lw = wd.textlength(_short, font=_lf)
        _nsize = 84
        _nf = _mono(_nsize)
        while _nsize > 44 and 480 + wd.textlength(repo["name"], font=_nf) > WW - 48 - _lw - 48:
            _nsize -= 4
            _nf = _mono(_nsize)
        wd.text((480, 52), repo["name"], font=_nf, fill=(170, 170, 170))
        wd.text((WW - 48 - _lw, 56), _short, font=_lf, fill="#ffd60a")
    else:
        wd.text((480, 52), repo["name"], font=_mono(84), fill=(170, 170, 170))
    win.paste(body, ((WW - body.width) // 2, TITLE_H))
    img.paste(win, (WX, WY), _rounded_mask((WW, WH), 80))
    d.rounded_rectangle([WX, WY, WX + WW - 1, WY + WH - 1], radius=80,
                        outline=INK, width=8)

    # ---- terminal panel ----
    ty = WY + WH + 72
    PANEL_H = 300
    panel = Image.new("RGB", (WW, PANEL_H), (20, 20, 26))
    pd = ImageDraw.Draw(panel)
    for i, c in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
        pd.ellipse([80 + i * 88, 52, 80 + i * 88 + 48, 100], fill=c)
    pd.text((392, 44), "terminal", font=_mono(64), fill=(130, 130, 130))
    cmd = en["install"]
    # Shrink to fit; if even the smallest readable size overflows,
    # wrap onto a second line instead of clipping the command
    # (the old floor of 60 with no wrap cut long commands off-panel).
    tsize = 88
    while tsize > 44 and pd.textlength("$ " + cmd, font=_mono(tsize, True)) > WW - 240:
        tsize -= 4
    if pd.textlength("$ " + cmd, font=_mono(tsize, True)) > WW - 240:
        words = cmd.split(" ")
        half = len(cmd) // 2
        cut = min(range(len(words) - 1),
                  key=lambda i: abs(len(" ".join(words[:i + 1])) - half)) + 1
        lines = [" ".join(words[:cut]), " ".join(words[cut:])]
        tf = _mono(56, True)
        pd.text((88, 140), "$ ", font=tf, fill="#ffd60a")
        pd.text((88 + pd.textlength("$ ", font=tf), 140), lines[0], font=tf,
                fill=(255, 255, 255))
        pd.text((88, 216), "  " + lines[1], font=tf, fill=(255, 255, 255))
        cx = 88 + pd.textlength("  " + lines[1], font=tf) + 32
        pd.rectangle([cx, 220, cx + 40, 276], fill="#ffd60a")
    else:
        tf = _mono(tsize, True)
        px, py = 88, 168
        pd.text((px, py), "$ ", font=tf, fill="#ffd60a")
        px += pd.textlength("$ ", font=tf)
        pd.text((px, py), cmd, font=tf, fill=(255, 255, 255))
        cx = px + pd.textlength(cmd, font=tf) + 32
        pd.rectangle([cx, py + 4, cx + 48, py + 100], fill="#ffd60a")
    img.paste(panel, (WX, ty), _rounded_mask((WW, PANEL_H), 56))
    d.rounded_rectangle([WX, ty, WX + WW - 1, ty + PANEL_H - 1], radius=56,
                        outline=INK, width=8)

    # ---- footer zone: full explanation, then COCOK BUAT ----
    fy = ty + PANEL_H + 72
    d.rounded_rectangle([MX - 40, fy - 24, MX + WW + 40, 3840],
                        radius=64, fill=CARD, outline=INK, width=8)
    fy += 48
    gf = _font("Poppins-ExtraBold.ttf", 480)
    d.text((MX + WW - d.textlength(f"{idx + 1:02d}", font=gf), H - 736),
           f"{idx + 1:02d}", font=gf, fill=GHOST)
    f_pen = _font("Poppins-SemiBold.ttf", 84)
    f_cocok_lbl = _font("Poppins-Bold.ttf", 88)
    f_cocok = _font("Poppins-SemiBold.ttf", 84)
    # Reserve the ghost-numeral column (right ~680px): the big "01"
    # watermark sits at x >= W-MX-~580, y >= H-736, and the text is
    # drawn over it, so a long COCOK BUAT line used to run underneath
    # the digits (e.g. "...mau agent kamu" under "01" in edisi #32).
    cocok_lines = wrap(d, repo["cocok"], f_cocok, WW - 680)
    cocok_h = 112 + len(cocok_lines) * 112 + 40
    pen_lines = wrap(d, repo["desc"], f_pen, WW - 680)
    max_pen = max(1, (3800 - fy - cocok_h) // 112)
    if len(pen_lines) > max_pen:
        pen_lines = pen_lines[:max_pen]
        pen_lines[-1] = pen_lines[-1].rsplit(" ", 1)[0] + "…"
    for line in pen_lines:
        d.text((MX, fy), line, font=f_pen, fill=(51, 51, 51))
        fy += 112
    fy += 40
    d.text((MX, fy), "COCOK BUAT:", font=f_cocok_lbl, fill=ORANGE)
    fy += 112
    for line in cocok_lines:
        d.text((MX, fy), line, font=f_cocok, fill=(51, 51, 51))
        fy += 112
    footer(d, page, total)
    return img


def closing(spec):
    agent = spec["agent"].upper()
    nxt = spec["next"]
    total = len(spec["repos"]) + 3
    img, d = base(total - 1, panel="full")
    ep = spec.get("episode")
    kick = f"PENUTUP // SPILL REPO {agent}"
    if ep:
        kick = f"PENUTUP // SPILL REPO {agent} // EDISI #{int(ep):02d}"
    kick_f = fit_font(d, kick, 24, X(TEXT_W), bold=False)
    d.text((X(TEXT_LEFT), X(168)), kick, font=kick_f, fill=GRY)
    tf = f(80)
    d.text((X(TEXT_LEFT), X(210)), "UDAH,", font=tf, fill=INK)
    orange_keyword(d, X(TEXT_LEFT), X(306), "ITU DULU.", size=88)
    lines = [
        "Link tiap repo ada di slide-nya masing-masing.",
        f"Besok giliran repo skill {nxt}.",
        "Follow @peka.ai.id biar nggak ketinggalan spill berikutnya.",
        "Save postingan ini buat stok.",
    ]
    ly = 464
    for text in lines:
        for ln in wrap(d, text, f(30, False), X(TEXT_W)):
            d.text((X(TEXT_LEFT), X(ly)), ln, font=f(30, False), fill=DESC)
            ly += 42
        ly += 20
    footer(d, total - 1, total)
    return img


def follow(spec):
    """Closing CTA slide (standing rule 2026-10-25): follow + community."""
    total = len(spec["repos"]) + 3
    img, d = base(total, panel="full")
    d.text((X(TEXT_LEFT), X(168)), "IKUTI PEKA AI", font=mono(24), fill=GRY)
    tf = f(80)
    d.text((X(TEXT_LEFT), X(210)), "FOLLOW", font=tf, fill=INK)
    orange_keyword(d, X(TEXT_LEFT), X(306), "DAN GABUNG.", size=84)
    lines = [
        "Follow @peka.ai.id di Instagram, Threads, dan TikTok.",
        "Gabung grup WhatsApp Peka AI lewat s.peka.ai.id/gabung.",
        "Save dan share postingan ini buat stok.",
    ]
    ly = 464
    for text in lines:
        for ln in wrap(d, text, f(30, False), X(TEXT_W)):
            d.text((X(TEXT_LEFT), X(ly)), ln, font=f(30, False), fill=DESC)
            ly += 42
        ly += 20
    footer(d, total, total)
    return img


def main():
    with open(sys.argv[1]) as fh:
        spec = json.load(fh)
    out = spec["out_dir"]
    os.makedirs(out, exist_ok=True)
    cover(spec).save(os.path.join(out, "repo-01.png"))
    for i, repo in enumerate(spec["repos"]):
        repo_slide(spec, i, repo).save(os.path.join(out, f"repo-{i + 2:02d}.png"))
    closing(spec).save(os.path.join(out, f"repo-{len(spec['repos']) + 2:02d}.png"))
    follow(spec).save(os.path.join(out, f"repo-{len(spec['repos']) + 3:02d}.png"))
    print("done:", sorted(os.listdir(out)))


if __name__ == "__main__":
    main()
