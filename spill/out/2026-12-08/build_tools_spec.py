#!/usr/bin/env python3
"""SPILL #49 (Antigravity, 2026-12-08): add 5 repos to tools.json + write spec.json.
Desc/cocok written from verified GitHub API data. No em/en-dash anywhere.
"""
import json
from pathlib import Path

TOOLS = Path("/home/hatch/workspace/peka-tools/tools.json")
OUT = Path("/home/hatch/workspace/peka-content/spill/out/2026-12-08")
SLUG = "spill-repo-skill-antigravity-edisi-49"

REPOS = [
    {
        "name": "Bhanunamikaze/Agentic-SEO-Skill",
        "owner": "Bhanunamikaze",
        "repo": "Agentic-SEO-Skill",
        "stars": 1126,
        "stars_display": "1RB",
        "forks": 164,
        "language": "Python",
        "license": "MIT",
        "desc": "Skill SEO yang dibuat khusus buat LLM, jadi Antigravity kamu bisa analisis SEO kayak konsultan beneran. Di dalamnya ada 16 sub-skill khusus, 10 agent spesialis, dan 88 script utilitas yang ngumpulin bukti langsung dari situs yang dianalisis. Cara kerjanya: kamu kasih URL atau topik, agent-nya ngecek struktur halaman, kata kunci, sampai performa teknis, lalu ngasih rekomendasi yang bisa langsung dieksekusi. Cocok buat yang ngelola website atau blog dan pengin traffic organik naik tanpa hire konsultan. Semua buktinya diambil dari data nyata, bukan tebakan model.",
        "cocok": "Buat pemilik website dan penulis blog yang mau analisis SEO lengkap langsung dari Antigravity.",
        "shortlink": "https://s.peka.ai.id/YDOSxD",
    },
    {
        "name": "zou172866/Antigravity-agy-dart",
        "owner": "zou172866",
        "repo": "Antigravity-agy-dart",
        "stars": 370,
        "stars_display": "370",
        "forks": 13,
        "language": "JavaScript",
        "license": "MIT",
        "desc": "Plugin Antigravity yang bikin cache kerja lebih keras buat kamu. Dia naikin cache hit, jagain cache biar tetap hangat otomatis, dan ngelindungin kuota konteks biar nggak cepat habis. Ada juga tampilan pemakaian konteks secara live, jadi kamu bisa lihat sendiri sisa kuota sebelum sesi crash. Kalau sesi sempat crash, plugin ini bisa nyelametin dan balikin sesinya. Hasilnya: token lebih hemat, sesi lebih stabil, dan kerja di Antigravity jadi lebih tenang.",
        "cocok": "Buat pengguna Antigravity yang sering kehabisan konteks di tengah sesi panjang.",
        "shortlink": "https://s.peka.ai.id/R12skI",
    },
    {
        "name": "Anarcadia/chuanban-antigravity-theme-patch",
        "owner": "Anarcadia",
        "repo": "chuanban-antigravity-theme-patch",
        "stars": 1176,
        "stars_display": "1RB",
        "forks": 62,
        "language": "JavaScript",
        "license": "MIT",
        "desc": "Patch buat Antigravity desktop yang bikin tampilannya lebih enak dilihat dan lebih gampang dipakai. Ada tiga preset warna kertas hangat, pilihan font tiga lapis, plus lokalisasi Mandarin sebagian buat menu yang tadinya berbahasa Inggris. Instalasi dipandu skill, jadi patch-nya pasang sendiri lewat panduan langkah demi langkah tanpa utak-atik file manual. Patch ini juga memperbaiki bug deadlock di pengaturan dan disuntikkan lewat CDP tanpa mengubah file asli Antigravity. Tampilan jadi lebih nyaman, dan risiko rusak waktu update jadi lebih kecil.",
        "cocok": "Buat pengguna Antigravity desktop yang pengin tampilan lebih nyaman dan menu berbahasa Mandarin.",
        "shortlink": "https://s.peka.ai.id/koEm1G",
    },
    {
        "name": "0x0funky/agent-sprite-forge",
        "owner": "0x0funky",
        "repo": "agent-sprite-forge",
        "stars": 6640,
        "stars_display": "7RB",
        "forks": 670,
        "language": "Python",
        "license": "MIT",
        "desc": "Skill agent buat bikin sprite sheet 2D, peta, frame PNG transparan, dan GIF animasi, semuanya dari satu prompt teks. Kamu tinggal ketik deskripsi karakternya, agent-nya yang gambar frame demi frame sampai jadi sprite sheet siap pakai. Hasilnya rapi dan konsisten, cocok buat game 2D, prototipe, atau aset pixel art. Skill ini juga mendokumentasikan cara pakai image lewat Antigravity CLI, jadi alurnya nyambung sama workflow Antigravity. Buat yang bikin game indie, ini motong waktu gambar aset dari berjam-jam jadi hitungan menit.",
        "cocok": "Buat developer game indie yang butuh aset sprite 2D cepat dari prompt teks.",
        "shortlink": "https://s.peka.ai.id/u6D4h3",
    },
    {
        "name": "TheAutomatic/antigravity-context-autofix",
        "owner": "TheAutomatic",
        "repo": "antigravity-context-autofix",
        "stars": 47,
        "stars_display": "47",
        "forks": 7,
        "language": "Python",
        "license": None,
        "desc": "Patcher yang ngebuka kunci context window penuh 1 juta token di Antigravity. Tool ini nyari otomatis lokasi pclntab Go di berbagai versi Antigravity, lalu nge-patch supaya batas konteks naik ke 983K dan budget rules AGENTS.md jadi 1MiB atau 128K. Mendukung Antigravity IDE, Desktop, dan agy CLI, di Windows maupun Linux. Buat yang kerja di codebase besar, konteks 1 juta token artinya agent bisa baca jauh lebih banyak file tanpa lupa awal percakapan. Patch sekali, konteks lega berkali-kali.",
        "cocok": "Buat pengguna Antigravity yang kerja di codebase besar dan butuh konteks 1 juta token.",
        "shortlink": "https://s.peka.ai.id/NveHBx",
    },
]

# sanity: no em/en-dash in any text field
for r in REPOS:
    for k in ("desc", "cocok"):
        assert "\u2014" not in r[k] and "\u2013" not in r[k], f"dash in {r['name']} {k}"

# --- tools.json ---
data = json.loads(TOOLS.read_text())
existing = {t["name"] for t in data["tools"]}
added = []
for r in REPOS:
    if r["name"] in existing:
        print("SKIP duplicate:", r["name"])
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
        "category": "ANTIGRAVITY",
        "agent": "ANTIGRAVITY",
        "date": "2026-12-08",
        "tags": ["ANTIGRAVITY", "Skill", r["language"]],
        "origin": "KURASI",
        "edition": 49,
        "edition_label": "Edisi #49",
        "blog": SLUG,
    }
    data["tools"].append(entry)
    added.append(r["name"])
TOOLS.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
print("tools.json added:", added, "| total tools now:", len(data["tools"]))

# --- spec.json ---
spec = {
    "agent": "ANTIGRAVITY",
    "next": "CLAUDE",
    "episode": 49,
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
    "out_dir": "/home/hatch/workspace/peka-content/spill/out/2026-12-08/carousel",
}
(OUT / "spec.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n")
print("spec.json written")
