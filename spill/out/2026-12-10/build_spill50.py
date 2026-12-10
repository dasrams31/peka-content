#!/usr/bin/env python3
"""SPILL #50 (CLAUDE, 2026-12-10): admin shortlinks + tools.json + spec.json.
Repos verified via GitHub API 2026-12-10, all outside posted.log.
Desc/cocok written from verified API data. No em/en-dash anywhere.
"""
import json
import secrets
import sqlite3
import string
from pathlib import Path

DB = "/home/hatch/workspace/peka-shortlink/data/shortlink.db"
TOOLS = Path("/home/hatch/workspace/peka-tools/tools.json")
OUT = Path("/home/hatch/workspace/peka-content/spill/out/2026-12-10")
OUT.mkdir(parents=True, exist_ok=True)
ALPHABET = string.ascii_letters + string.digits
SLUG = "spill-repo-skill-claude-edisi-50"

REPOS = [
    {
        "name": "kaomei/stickman-video-director",
        "owner": "kaomei",
        "repo": "stickman-video-director",
        "stars": 11053,
        "stars_display": "11RB",
        "forks": 1839,
        "language": "Python",
        "license": "MIT",
        "desc": "Skill buat Claude Code, Codex, dan agent lain yang ngubah naskah apa pun jadi video animasi stickman. Ada 20 lebih gaya animasi, lengkap dengan voiceover, caption, dan efek suara, jadi videonya langsung siap tayang. Cocok buat konten faceless di YouTube, Shorts, dan TikTok tanpa perlu muncul di depan kamera. Cara kerjanya: kamu kasih naskah, agent-nya yang ngatur adegan, gerakan, sampai timing suaranya. Hasilnya video animasi yang konsisten dan gampang diulang buat seri konten. Gratis dan open source di bawah lisensi MIT.",
        "cocok": "Buat kreator konten faceless yang mau produksi video animasi stickman dari naskah tanpa ribet.",
    },
    {
        "name": "chuspeeism/dashi-ppt-skill",
        "owner": "chuspeeism",
        "repo": "dashi-ppt-skill",
        "stars": 11741,
        "stars_display": "12RB",
        "forks": 967,
        "language": "JavaScript",
        "license": "AGPL-3.0",
        "desc": "Skill AI yang bikin presentasi langsung dari perintah teks, lengkap dengan beberapa tema visual yang bisa dipilih. Hasilnya bisa diedit langsung di browser, lalu diekspor ke HTML, PDF, atau PPTX sesuai kebutuhan. Kamu tinggal jelasin isi presentasinya, agent-nya yang nyusun slide, layout, dan tampilannya. Cocok buat yang sering bikin deck dadakan buat kerja, kuliah, atau pitching. Nggak perlu lagi mulai dari slide kosong atau utak-atik template manual. Semua hasil akhirnya rapi dan siap presentasi.",
        "cocok": "Buat pekerja dan mahasiswa yang butuh presentasi rapi dalam waktu singkat.",
    },
    {
        "name": "tradermonty/claude-trading-skills",
        "owner": "tradermonty",
        "repo": "claude-trading-skills",
        "stars": 10495,
        "stars_display": "10RB",
        "forks": 1553,
        "language": "Python",
        "license": "MIT",
        "desc": "Kumpulan skill Claude Code buat investor dan trader saham. Isinya analisis pasar, charting teknikal, kalender ekonomi, screener saham, sampai pengembangan strategi trading. Kamu bisa minta agent-nya ngecek kondisi pasar hari ini, bandingin beberapa saham, atau nyusun rencana trading berdasarkan data. Semua analisisnya berbasis data pasar nyata, bukan sekadar opini model. Cocok buat yang aktif mantau portofolio dan mau riset lebih cepat sebelum ambil keputusan. Skill ini ngebantu kerja riset yang biasanya makan waktu berjam-jam jadi hitungan menit.",
        "cocok": "Buat investor dan trader saham yang mau riset pasar lebih cepat langsung dari Claude Code.",
    },
    {
        "name": "ScrapeCreators/social-media-research-skills",
        "owner": "ScrapeCreators",
        "repo": "social-media-research-skills",
        "stars": 9236,
        "stars_display": "9RB",
        "forks": 370,
        "language": "Python",
        "license": "MIT",
        "desc": "Skill riset media sosial buat agent AI yang jalan di Claude Code, Cursor, Codex, sampai Gemini CLI. Dia bisa nyari postingan outlier, ngulik komentar, ngebongkar strategi kompetitor, sampai mantau tren dan iklan di TikTok, Instagram, YouTube, Reddit, X, dan LinkedIn. Kamu tinggal kasih topik atau akun, agent-nya yang ngumpulin data dan nyusun temuannya jadi laporan. Cocok buat kreator, marketer, dan tim konten yang butuh riset cepat sebelum bikin konten. Datanya diambil dari platform beneran, jadi insight-nya bisa langsung dipakai buat strategi.",
        "cocok": "Buat kreator dan marketer yang butuh riset medsos cepat sebelum bikin konten.",
    },
    {
        "name": "Master-cai/Research-Paper-Writing-Skills",
        "owner": "Master-cai",
        "repo": "Research-Paper-Writing-Skills",
        "stars": 8950,
        "stars_display": "9RB",
        "forks": 412,
        "language": None,
        "license": "MIT",
        "desc": "Paket skill buat nulis paper riset di bidang ML, CV, dan NLP, disusun dari catatan terbuka Prof. Peng Sida. Skill ini ngebantu nyusun struktur paper, nulis bagian demi bagian, sampai ngecek konsistensi argumen dan sitasi. Cara kerjanya: kamu kasih topik dan draf awal, agent-nya yang bantu ngerapihin alur, bahasa akademik, dan format penulisannya. Cocok buat mahasiswa dan peneliti yang lagi nulis paper dan mau prosesnya lebih terarah. Skill ini jalan di Codex, Claude Code, dan Gemini, jadi bisa dipakai di agent favoritmu.",
        "cocok": "Buat mahasiswa dan peneliti ML, CV, dan NLP yang lagi nulis paper riset.",
    },
]

# sanity: no em/en-dash in any text field
for r in REPOS:
    for k, v in r.items():
        if isinstance(v, str) and ("\u2014" in v or "\u2013" in v):
            raise SystemExit(f"dash found in {r['name']} {k}")

# 1. admin shortlinks, direct DB insert
conn = sqlite3.connect(DB)
cur = conn.cursor()

def make_code(target):
    for _ in range(20):
        code = "".join(secrets.choice(ALPHABET) for _ in range(6))
        cur.execute("SELECT 1 FROM links WHERE code = ?", (code,))
        if cur.fetchone() is None:
            break
    else:
        raise SystemExit("could not find a unique code")
    cur.execute(
        "INSERT INTO links (user_id, ip_hash, code, target_url, is_active, clicks)"
        " VALUES (1, '12ca17b49af2289436f303e0166030a2', ?, ?, 1, 0)",
        (code, target),
    )
    conn.commit()
    return code

shortlinks = {}
for r in REPOS:
    long_url = f"https://github.com/{r['name']}"
    code = make_code(long_url)
    r["shortlink"] = f"https://s.peka.ai.id/{code}"
    shortlinks[long_url] = r["shortlink"]
    print(r["name"], "->", r["shortlink"])

(OUT / "shortlinks.json").write_text(json.dumps(shortlinks, indent=1, ensure_ascii=False) + "\n")
print("saved", OUT / "shortlinks.json")

# 2. tools.json (skip duplicates by name)
tools_data = json.loads(TOOLS.read_text())
existing = {e["name"] for e in tools_data["tools"]}
for r in REPOS:
    if r["name"] in existing:
        print("SKIP duplicate in tools.json:", r["name"])
        continue
    entry = {
        "name": r["name"],
        "owner": r["owner"],
        "repo": r["repo"],
        "url": f"https://github.com/{r['name']}",
        "stars": r["stars"],
        "stars_display": r["stars_display"],
        "forks": r["forks"],
        "language": r["language"],
        "license": r["license"],
        "desc": r["desc"],
        "cocok": r["cocok"],
        "category": "CLAUDE",
        "agent": "CLAUDE",
        "date": "2026-12-10",
        "tags": ["CLAUDE", "Skill"] + ([r["language"]] if r["language"] else []),
        "origin": "KURASI",
        "edition": 50,
        "edition_label": "Edisi #50",
        "blog": SLUG,
    }
    tools_data["tools"].append(entry)
    print("added to tools.json:", r["name"])
TOOLS.write_text(json.dumps(tools_data, indent=2, ensure_ascii=False) + "\n")

# 3. spec.json for the carousel generator
spec = {
    "agent": "CLAUDE",
    "next": "HERMES",
    "episode": 50,
    "repos": [
        {
            "name": r["name"],
            "stars": r["stars_display"],
            "desc": r["desc"],
            "cocok": r["cocok"],
            "shortlink": r["shortlink"],
        }
        for r in REPOS
    ],
    "out_dir": "/home/hatch/workspace/peka-content/spill/out/2026-12-10/carousel",
}
(OUT / "spec.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n")
print("saved", OUT / "spec.json")
