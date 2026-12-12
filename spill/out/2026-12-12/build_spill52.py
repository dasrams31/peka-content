#!/usr/bin/env python3
"""SPILL #52 (OPENCODE, 2026-12-12): tools.json + spec.json.
Repos verified via GitHub API 2026-12-12, all outside posted.log.
Shortlinks already created by make_shortlinks.py (admin DB, user_id 1).
"""
import json
from pathlib import Path

TOOLS = Path("/home/hatch/workspace/peka-tools/tools.json")
OUT = Path("/home/hatch/workspace/peka-content/spill/out/2026-12-12")
SLUG = "spill-repo-skill-opencode-edisi-52"

REPOS = [
    {
        "name": "agent-sh/agentsys", "owner": "agent-sh", "repo": "agentsys",
        "stars": 1035, "stars_display": "1RB", "forks": 118,
        "language": "JavaScript", "license": "MIT", "updated": "2026-12-05",
        "desc": "AI nulis kode, repo ini yang ngurus sisanya. Isinya 24 plugin, 49 agent, dan 44 skill buat Claude Code, OpenCode, Codex, Cursor, dan Kiro, jadi satu paket yang sama bisa dipakai lintas agent. Kamu nggak perlu lagi nyusun skill dan agent dari nol buat tiap tool, tinggal pasang paketnya dan pakai yang kamu butuhin. Karena isinya banyak, repo ini enak buat titik mulai sebelum kamu bikin skill sendiri. Gratis dan open source di bawah lisensi MIT.",
        "cocok": "Buat pengguna OpenCode yang mau paket plugin, agent, dan skill siap pakai tanpa nyusun dari nol.",
    },
    {
        "name": "mohak34/opencode-notifier", "owner": "mohak34", "repo": "opencode-notifier",
        "stars": 871, "stars_display": "871", "forks": 90,
        "language": "TypeScript", "license": "MIT", "updated": "2026-12-09",
        "desc": "Plugin OpenCode yang ngirim notifikasi desktop plus suara pas agent butuh izin, selesai kerja, atau kena error. Jadi kamu nggak perlu mantengin terminal terus selama agent jalan, cukup tunggu notifnya muncul. Ini ngebantu banget buat tugas panjang, karena momen agent berhenti nunggu izin sering nggak ketahuan dan bikin kerjaan molor. Pasang pluginnya, jalanin tugas seperti biasa, lalu pindah ke kerjaan lain dengan tenang. Gratis dan open source di bawah lisensi MIT.",
        "cocok": "Buat pengguna OpenCode yang sering ninggalin agent jalan lama dan nggak mau kelewatan momen izin atau selesai.",
    },
    {
        "name": "ianjwhite99/opencode-with-claude", "owner": "ianjwhite99", "repo": "opencode-with-claude",
        "stars": 634, "stars_display": "634", "forks": 37,
        "language": "JavaScript", "license": "MIT", "updated": "2026-11-13",
        "desc": "Plugin OpenCode buat memakai langganan Claude Max atau Pro yang sudah kamu punya, lewat Meridian. Jadi kamu bisa tetap kerja di OpenCode sambil memakai langganan Claude yang sudah dibayar, tanpa pindah tool. Cara pakainya: pasang pluginnya di OpenCode, sambungkan langganan Claude kamu, lalu pilih modelnya seperti biasa. Buat yang sudah langganan Claude dan lebih nyaman di OpenCode, ini jalan tengah yang praktis. Gratis dan open source di bawah lisensi MIT.",
        "cocok": "Buat pengguna OpenCode yang sudah langganan Claude Pro atau Max dan mau memakainya di OpenCode.",
    },
    {
        "name": "shekohex/opencode-pty", "owner": "shekohex", "repo": "opencode-pty",
        "stars": 618, "stars_display": "618", "forks": 68,
        "language": "TypeScript", "license": "MIT", "updated": "2026-10-01",
        "desc": "Plugin OpenCode buat ngatur terminal interaktif atau PTY langsung dari agent. Agent bisa jalanin proses di background, ngirim input ke proses yang lagi jalan, dan baca outputnya dengan filter regex. Ini kepakai buat proses yang nggak sekali jalan, misalnya server lokal atau perintah yang nunggu jawaban di tengah jalan. Kamu nggak perlu lagi buka terminal terpisah dan nyalin output manual ke agent. Gratis dan open source di bawah lisensi MIT.",
        "cocok": "Buat pengguna OpenCode yang sering jalanin server lokal atau proses background yang butuh input di tengah jalan.",
    },
    {
        "name": "ZaxbyHub/opencode-swarm", "owner": "ZaxbyHub", "repo": "opencode-swarm",
        "stars": 558, "stars_display": "558", "forks": 65,
        "language": "TypeScript", "license": "MIT", "updated": "2026-12-12",
        "desc": "Plugin swarm buat OpenCode dengan pola hub-and-spoke dan satu agent arsitek di tengahnya. Agent arsitek yang ngatur arah kerja, lalu agent lain bisa diajak konsultasi sebagai ahli, nulis kode, dan ngecek hasil lewat QA review. Pola ini bikin tugas besar dibagi ke peran yang jelas, bukan satu agent ngerjain semuanya sendirian. Hasilnya alur kerja lebih rapi karena ada yang merancang, ada yang mengeksekusi, ada yang memeriksa. Gratis dan open source di bawah lisensi MIT.",
        "cocok": "Buat pengguna OpenCode yang mau bagi tugas besar ke beberapa agent dengan peran arsitek, ahli, dan QA.",
    },
]

for r in REPOS:
    for k, v in r.items():
        if isinstance(v, str) and ("\u2014" in v or "\u2013" in v):
            raise SystemExit(f"dash found in {r['name']} {k}")

shortlinks = json.loads((OUT / "shortlinks.json").read_text())
for r in REPOS:
    r["shortlink"] = shortlinks[f"https://github.com/{r['name']}"]

tools_data = json.loads(TOOLS.read_text())
existing = {e["name"] for e in tools_data["tools"]}
for r in REPOS:
    if r["name"] in existing:
        print("SKIP duplicate in tools.json:", r["name"])
        continue
    entry = {
        "name": r["name"], "owner": r["owner"], "repo": r["repo"],
        "url": f"https://github.com/{r['name']}",
        "stars": r["stars"], "stars_display": r["stars_display"],
        "forks": r["forks"], "language": r["language"], "license": r["license"],
        "desc": r["desc"], "cocok": r["cocok"],
        "category": "OPENCODE", "agent": "OPENCODE", "date": "2026-12-12",
        "tags": ["OPENCODE", "Skill", r["language"]],
        "origin": "KURASI", "edition": 52, "edition_label": "Edisi #52",
        "blog": SLUG,
    }
    tools_data["tools"].append(entry)
    print("added to tools.json:", r["name"])
TOOLS.write_text(json.dumps(tools_data, indent=2, ensure_ascii=False) + "\n")

spec = {
    "agent": "OPENCODE", "next": "ANTIGRAVITY", "episode": 52,
    "repos": [
        {"name": r["name"], "stars": r["stars_display"], "desc": r["desc"],
         "cocok": r["cocok"], "shortlink": r["shortlink"]}
        for r in REPOS
    ],
    "out_dir": "/home/hatch/workspace/peka-content/spill/out/2026-12-12/carousel",
}
(OUT / "spec.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n")
print("saved", OUT / "spec.json")
