#!/usr/bin/env python3
"""SPILL #51 (HERMES, 2026-12-11): tools.json + spec.json.
Repos verified via GitHub API 2026-12-11, all outside posted.log.
Shortlinks already created by make_shortlinks.py (admin DB, user_id 1).
Desc/cocok written from verified API data. No em/en-dash anywhere.
"""
import json
from pathlib import Path

TOOLS = Path("/home/hatch/workspace/peka-tools/tools.json")
OUT = Path("/home/hatch/workspace/peka-content/spill/out/2026-12-11")
SLUG = "spill-repo-skill-hermes-edisi-51"

REPOS = [
    {
        "name": "Cranot/super-hermes",
        "owner": "Cranot",
        "repo": "super-hermes",
        "stars": 525,
        "stars_display": "525",
        "forks": 31,
        "language": "PowerShell",
        "license": "MIT",
        "desc": "Skill yang ngajarin Hermes Agent nulis prompt analitisnya sendiri, jadi agent-nya makin jago mikir sebelum eksekusi. Kamu nggak perlu lagi nulis prompt panjang manual buat tiap analisis, agent-nya yang nyusun kerangka berpikirnya dari skill ini. Cara kerjanya: pasang skill-nya ke Hermes Agent, lalu agent otomatis pakai pola prompt analitis setiap kali nerima tugas yang butuh penalaran. Hasilnya jawaban yang lebih terstruktur, lengkap dengan alasan di balik tiap kesimpulan. Skill ini ringan dan fokus ke satu hal, jadi gampang dipadukan sama skill lain di Hermes Agent. Gratis dan open source di bawah lisensi MIT.",
        "cocok": "Buat pengguna Hermes Agent yang mau jawaban agent-nya lebih analitis dan terstruktur tanpa nulis prompt panjang manual.",
    },
    {
        "name": "JPeetz/Hermes-Studio",
        "owner": "JPeetz",
        "repo": "Hermes-Studio",
        "stars": 434,
        "stars_display": "434",
        "forks": 91,
        "language": "TypeScript",
        "license": None,
        "desc": "Dashboard web buat Hermes Agent yang bikin kamu bisa ngobrol, mantau memori, ngatur skill, sampai ngecek terminal, semua dari satu layar. Kamu nggak perlu lagi bolak-balik terminal buat lihat agent-nya lagi ngapain, semuanya tampil rapi di browser. Ada juga fitur approval, jadi tiap aksi penting agent bisa kamu setujui dulu sebelum jalan. Fitur orkestrasi multi-agent-nya bikin kamu bisa jalanin beberapa agent sekaligus dari satu tempat. Dashboard ini self-hosted, jadi datanya tetap di mesin kamu sendiri. Cocok buat yang udah jalanin Hermes Agent tiap hari dan pengin kendali yang lebih enak dilihat.",
        "cocok": "Buat pengguna Hermes Agent yang mau mantau dan ngendaliin agent-nya lewat dashboard web, bukan cuma terminal.",
    },
    {
        "name": "witt3rd/oh-my-hermes",
        "owner": "witt3rd",
        "repo": "oh-my-hermes",
        "stars": 412,
        "stars_display": "412",
        "forks": 38,
        "language": "Python",
        "license": "MIT",
        "desc": "Skill orkestrasi multi-agent buat Hermes Agent, terinspirasi oh-my-claudecode tapi dibangun ulang khusus buat Hermes. Kamu bisa jalanin beberapa agent sekaligus, masing-masing dengan peran dan tugasnya sendiri, lalu mereka kerja bareng dalam satu alur. Skill ini pakai primitif bawaan Hermes, jadi integrasinya rapi dan nggak maksa pola dari agent lain. Cara pakainya: pasang skill-nya, bagi tugas besar jadi peran-peran kecil, lalu biarin agent-agent itu saling lempar hasil. Hasilnya kerjaan kompleks kelar lebih cepat karena dikerjain bareng-bareng, bukan satu agent sendirian. Gratis dan open source di bawah lisensi MIT.",
        "cocok": "Buat pengguna Hermes Agent yang mau bagi kerjaan besar ke beberapa agent sekaligus dalam satu alur.",
    },
    {
        "name": "ashutoshsinghpr7/wikiskill",
        "owner": "ashutoshsinghpr7",
        "repo": "wikiskill",
        "stars": 297,
        "stars_display": "297",
        "forks": 27,
        "language": "Python",
        "license": "MIT",
        "desc": "Skill self-evolving buat Hermes Agent yang belajar dari wiki pengetahuannya sendiri, berbasis paper arXiv:2608.27454. Agent-nya nyimpen apa yang dia pelajari ke wiki internal, lalu skill berikutnya dibangun dari pengetahuan itu, jadi makin lama makin pinter. Cara kerjanya: tiap tugas yang selesai didokumentasikan rapi di wiki, lengkap dengan log run-nya, lalu skill baru diuji dengan gating terisolasi sebelum dipakai beneran. Hasilnya agent yang beneran berkembang dari pengalaman, bukan cuma ngulang pola yang sama. Implementasinya ngikutin Algorithm 1 dari paper-nya dengan setia, jadi buat yang suka riset, ini bahan belajar yang solid. Gratis dan open source di bawah lisensi MIT.",
        "cocok": "Buat pengguna Hermes Agent yang pengin agent-nya belajar dan nambah skill sendiri dari pengalaman.",
    },
    {
        "name": "techjanitor/botmaker",
        "owner": "techjanitor",
        "repo": "botmaker",
        "stars": 292,
        "stars_display": "292",
        "forks": 15,
        "language": "Python",
        "license": "MIT",
        "desc": "Skill plus SOUL buat Hermes Agent yang tugasnya cuma satu: bikin bot spesialis lain. Kamu tinggal bilang mau bot buat peran apa, agent-nya yang nyusun persona, skill, dan cara kerja bot barunya. Cara kerjanya: BotMaker jadi bot induk yang ngerancang bot anak sesuai kebutuhan, lengkap dengan SOUL-nya biar kepribadiannya konsisten. Hasilnya kamu bisa punya tim bot spesialis tanpa harus nulis konfigurasi satu per satu dari nol. Cocok buat yang sering butuh bot baru buat tugas berbeda-beda dan mau prosesnya cepat. Gratis dan open source di bawah lisensi MIT.",
        "cocok": "Buat pengguna Hermes Agent yang mau bikin bot spesialis baru dengan cepat tanpa nulis konfigurasi dari nol.",
    },
]

# sanity: no em/en-dash in any text field
for r in REPOS:
    for k, v in r.items():
        if isinstance(v, str) and ("\u2014" in v or "\u2013" in v):
            raise SystemExit(f"dash found in {r['name']} {k}")

shortlinks = json.loads((OUT / "shortlinks.json").read_text())
for r in REPOS:
    r["shortlink"] = shortlinks[f"https://github.com/{r['name']}"]

# tools.json (skip duplicates by name)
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
        "category": "HERMES",
        "agent": "HERMES",
        "date": "2026-12-11",
        "tags": ["HERMES", "Skill"] + ([r["language"]] if r["language"] else []),
        "origin": "KURASI",
        "edition": 51,
        "edition_label": "Edisi #51",
        "blog": SLUG,
    }
    tools_data["tools"].append(entry)
    print("added to tools.json:", r["name"])
TOOLS.write_text(json.dumps(tools_data, indent=2, ensure_ascii=False) + "\n")

# spec.json for the carousel generator
spec = {
    "agent": "HERMES",
    "next": "OPENCODE",
    "episode": 51,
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
    "out_dir": "/home/hatch/workspace/peka-content/spill/out/2026-12-11/carousel",
}
(OUT / "spec.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n")
print("saved", OUT / "spec.json")
