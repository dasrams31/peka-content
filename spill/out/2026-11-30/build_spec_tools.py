#!/usr/bin/env python3
"""Build spec.json + tools.json entries for SPILL #41 ANTIGRAVITY (2026-11-30)."""
import json

OUT = "/home/hatch/workspace/peka-content/spill/out/2026-11-30"
SLUG = "spill-repo-skill-antigravity-edisi-41"

REPOS = [
    {
        "name": "vudovn/ag-kit",
        "stars": "8RB",
        "stars_int": 8247,
        "forks": 1504,
        "language": "TypeScript",
        "license": "MIT",
        "updated": "2026-11-30",
        "shortlink": "https://s.peka.ai.id/EHglIl",
        "install": "npm install -g @vudovn/ag-kit",
        "desc": "AG Kit itu paket lengkap buat engineering agent di Google Antigravity, isinya rules, skill, agent spesialis, workflow, memori, sampai pengaman bawaan. Sekali pasang, kamu dapat 20 agent spesialis, 47 skill, dan 13 workflow yang saling nyambung, jadi agent kamu nggak cuma bisa ngoding tapi juga ngatur tugas dan ngecek hasil kerjanya sendiri. Ada memory persisten biar konteks project nggak hilang tiap sesi, plus hook pengaman yang ngeblok perintah berbahaya kayak hapus file sistem. Cara pakainya gampang: pasang paketnya, terus agent Antigravity kamu langsung kerja pakai kontrak workspace yang rapi. Hasilnya workflow agent lebih konsisten, lebih aman, dan gampang diaudit tiap langkahnya.",
        "cocok": "Kamu yang pakai Antigravity dan mau agent kamu kerja rapi kayak tim engineering beneran, bukan asal nebak.",
    },
    {
        "name": "google-deepmind/science-skills",
        "stars": "4RB",
        "stars_int": 3559,
        "forks": 413,
        "language": "Python",
        "license": "Apache-2.0",
        "updated": "2026-11-30",
        "shortlink": "https://s.peka.ai.id/apMdS2",
        "install": "npx skills add google-deepmind/science-skills/",
        "desc": "Science Skills itu 40 skill riset sains resmi dari Google DeepMind buat agent AI, dibikin supaya workflow riset ilmiah jalan lebih cepat dan lebih hemat token. Skill-nya ngajarin agent cara nyari literatur, ngecek sumber, sampai nyusun temuan jadi jawaban yang bisa dicek ulang. Semuanya open source dan dirancang buat kerja bareng Antigravity, jadi kamu tinggal pasang terus panggil skill yang sesuai topik riset kamu. Hasilnya agent kamu nggak cuma jawab dari hafalan, tapi riset beneran pakai sumber yang jelas. Ini repo paling resmi di edisi ini, langsung dari tim yang bikin modelnya.",
        "cocok": "Kamu yang riset sains atau skripsi dan mau agent yang jawabannya pakai sumber, bukan asal karang.",
    },
    {
        "name": "omer-metin/skills-for-antigravity",
        "stars": "242",
        "stars_int": 242,
        "forks": 33,
        "language": "Python",
        "license": "Apache-2.0",
        "updated": "2026-11-30",
        "shortlink": "https://s.peka.ai.id/U8qbNh",
        "install": "npx skills add omer-metin/skills-for-antigravity -g",
        "desc": "Skills for Antigravity itu koleksi 462+ skill siap pakai buat Antigravity, dari development, AI, sampai bisnis dan game dev. Tiap skill isinya pengetahuan spesialis yang bikin agent kamu langsung ngerti konteks bidangnya, nggak perlu dijelasin dari nol tiap kali. Cara pakainya simpel banget: salin skill yang kamu butuhin ke folder skill Antigravity, global atau per project, terus agent kamu bisa langsung bacain. Koleksinya gede banget, jadi hampir semua kebutuhan ada: React, Python, Docker, marketing, sampai biotech. Hasilnya agent kamu kerja kayak dibantuin ahli di bidangnya, bukan generalis yang nebak-nebak.",
        "cocok": "Kamu yang mau Antigravity kamu langsung jago di banyak bidang tanpa setup ribet.",
    },
    {
        "name": "RobinaMirbahar/My-antigravity-research-skills",
        "stars": "3",
        "stars_int": 3,
        "forks": 0,
        "language": "Python",
        "license": "MIT",
        "updated": "2026-11-29",
        "shortlink": "https://s.peka.ai.id/CwxAnf",
        "install": "npx skills add RobinaMirbahar/My-antigravity-research-skills -g",
        "desc": "My Antigravity Research Skills itu plugin riset dari Google Developer Expert, isinya 8 skill riset yang dibuka bertahap sesuai kebutuhan. Skill-nya ngajarin agent cara baca paper, ngecek angka statistik, sampai verifikasi DOI biar kutipannya beneran ada. Ada juga server MCP yang ngecek klaim ilmiah secara otomatis, plus simulator paper interaktif yang bisa dibuka di browser. Cara pakainya: pasang plugin-nya di Antigravity, terus kasih paper atau tabel benchmark ke agent kamu. Hasilnya riset kamu lebih bisa dipertanggungjawabkan, karena tiap angka sudah dicek, bukan sekadar diringkas.",
        "cocok": "Kamu yang sering kerja sama paper ilmiah dan mau agent yang ngecek datanya, bukan cuma ngeringkas.",
    },
    {
        "name": "RobinaMirbahar/antigravity-science-plugin-cookbook",
        "stars": "0",
        "stars_int": 0,
        "forks": 0,
        "language": "HTML",
        "license": "MIT",
        "updated": "2026-11-17",
        "shortlink": "https://s.peka.ai.id/HXWV6e",
        "install": "git clone https://github.com/RobinaMirbahar/antigravity-science-plugin-cookbook.git",
        "desc": "Antigravity Science Plugin Cookbook itu buku resep buat kamu yang mau bikin plugin Antigravity sendiri, khususnya buat dunia sains. Isinya contoh dan panduan lengkap: cara nulis skill PEP 723, lifecycle hook, sampai sidecar 3D Mol* buat nampilin molekul. Tiap contoh dijelasin langkah demi langkah, jadi kamu bisa ngikutin sambil ngebangun plugin kamu sendiri. Repo ini juga nunjukin cara plugin Science Skills dari DeepMind disusun, jadi kamu belajar dari contoh yang sudah jalan. Hasilnya kamu nggak cuma pakai plugin orang lain, tapi bisa bikin plugin sendiri yang kepakai di Antigravity.",
        "cocok": "Kamu yang mau naik level dari pemakai plugin jadi pembuat plugin Antigravity.",
    },
]

spec = {
    "agent": "ANTIGRAVITY",
    "next": "CLAUDE",
    "episode": 41,
    "repos": [
        {"name": r["name"], "stars": r["stars"], "desc": r["desc"],
         "cocok": r["cocok"], "shortlink": r["shortlink"],
         "install": r["install"]} for r in REPOS
    ],
    "out_dir": "/home/hatch/workspace/peka-content/spill/out/2026-11-30/carousel",
}
blob = json.dumps(spec, ensure_ascii=False)
assert "\u2014" not in blob and "\u2013" not in blob, "dash terlarang di spec"
with open(f"{OUT}/spec.json", "w") as fh:
    json.dump(spec, fh, ensure_ascii=False, indent=1)
print("spec.json written")

TOOLS = "/home/hatch/workspace/peka-tools/tools.json"
t = json.load(open(TOOLS))
names = {e["name"] for e in t["tools"]}
added = 0
for r in REPOS:
    if r["name"] in names:
        print("SKIP duplikat:", r["name"])
        continue
    owner, repo = r["name"].split("/", 1)
    t["tools"].append({
        "name": r["name"],
        "owner": owner,
        "repo": repo,
        "url": f"https://github.com/{r['name']}",
        "stars": r["stars_int"],
        "stars_display": r["stars"],
        "forks": r["forks"],
        "language": r["language"],
        "license": r["license"],
        "desc": r["desc"],
        "cocok": r["cocok"],
        "category": "Antigravity",
        "agent": "Antigravity",
        "edition": 41,
        "edition_label": "Edisi #41",
        "date": "2026-11-30",
        "blog": SLUG,
        "tags": ["Antigravity", "Skill", r["language"]],
        "origin": "SPILL",
    })
    added += 1
blob2 = json.dumps(t, ensure_ascii=False)
assert "\u2014" not in blob2 and "\u2013" not in blob2, "dash terlarang di tools"
with open(TOOLS, "w") as fh:
    json.dump(t, fh, ensure_ascii=False, indent=1)
print(f"tools.json: {added} ditambah, total {len(t['tools'])}")
