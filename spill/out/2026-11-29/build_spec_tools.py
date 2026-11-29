#!/usr/bin/env python3
"""Build spec.json + tools.json entries for SPILL #40 OPENCODE (2026-11-29)."""
import json

OUT = "/home/hatch/workspace/peka-content/spill/out/2026-11-29"
SLUG = "spill-repo-skill-opencode-edisi-40"

REPOS = [
    {
        "name": "backnotprop/pstack",
        "stars": "5RB",
        "stars_int": 5411,
        "forks": 408,
        "language": "TypeScript",
        "license": "MIT",
        "updated": "2026-11-29",
        "shortlink": "https://s.peka.ai.id/MQx0KD",
        "desc": "pstack itu paket skill dan prinsip buat engineering bareng AI yang ketat dan disiplin. Isinya ngajarin agent kamu kerja kayak engineer senior: nulis rencana dulu sebelum ngoding, ngecek asumsi, sampai ngetes hasil kerjanya sendiri. Skill-nya jalan di Claude, Codex, dan Pi, jadi satu paket bisa kepakai di banyak agent. Kamu tinggal pasang, terus agent kamu ngikutin alur kerja yang rapi tiap kali nerima tugas. Hasilnya kode yang keluar lebih gampang dicek, lebih jarang ngawur, dan gampang dilanjutin orang lain.",
        "cocok": "Kamu yang mau agent ngoding kamu kerja disiplin kayak engineer senior, bukan asal jadi.",
    },
    {
        "name": "lennney/stop-that-shit",
        "stars": "4RB",
        "stars_int": 4132,
        "forks": 85,
        "language": "JavaScript",
        "license": "MIT",
        "updated": "2026-11-29",
        "shortlink": "https://s.peka.ai.id/BENcPZ",
        "desc": "Stop That Shit itu Hook plus Skill Guard buat AI coding agent di Codex dan GPT. Tugasnya satu: nyegah agent ngelakuin hal yang nggak kamu minta, kayak nambahin hash, checksum, atau ngelebarin tugas sendiri di luar perintah. Guard-nya jalan di banyak platform, jadi perilakunya keawasin tiap kali agent kerja. Kamu tinggal pasang, terus agent kamu tetap di jalurnya walau tugasnya panjang. Hasilnya kerja agent lebih hemat token, lebih jarang revisi, dan nggak ada lagi kejutan di luar scope.",
        "cocok": "Kamu yang agent-nya sering nambah-nambahin kerjaan sendiri di luar perintah.",
    },
    {
        "name": "ljagiello/ctf-skills",
        "stars": "4RB",
        "stars_int": 3815,
        "forks": 450,
        "language": "Python",
        "license": "MIT",
        "updated": "2026-11-29",
        "shortlink": "https://s.peka.ai.id/6dZe3g",
        "desc": "CTF Skills itu kumpulan skill agent buat nyelesaiin tantangan CTF, dari web exploitation, binary pwn, crypto, reverse engineering, forensik, sampai OSINT. Tiap skill ngajarin agent langkah demi langkah cara nyerang satu kategori soal, jadi agent kamu nggak cuma nebak tapi ngikutin metode yang bener. Kamu tinggal panggil skill yang cocok sama kategorinya, terus agent kerja pakai tool yang tepat buat soal itu. Cocok buat latihan, lomba CTF, atau belajar keamanan sambil praktek langsung. Hasilnya agent kamu bisa bantu mecahin soal yang tadinya mentok berjam-jam.",
        "cocok": "Kamu yang main CTF atau belajar keamanan dan mau agent yang ngerti cara mecahin soalnya.",
    },
    {
        "name": "Weizhena/Deep-Research-skills",
        "stars": "3RB",
        "stars_int": 2624,
        "forks": 213,
        "language": "Python",
        "license": "MIT",
        "updated": "2026-11-29",
        "shortlink": "https://s.peka.ai.id/ObHMly",
        "desc": "Deep Research Skills itu skill riset mendalam yang terstruktur buat Claude Code, OpenCode, dan Codex, dengan kamu tetap pegang kendali di tiap langkah. Skill ini ngajarin agent cara nyusun pertanyaan riset, nyari sumber, ngecek kredibilitasnya, terus nyusun hasilnya jadi laporan yang rapi. Ada human-in-the-loop, jadi agent berhenti di titik penting buat nanya arah ke kamu sebelum lanjut. Kamu tinggal kasih topik, terus ikutin alurnya sampai laporan jadi. Hasilnya riset yang dalam tapi tetap sesuai maunya kamu, bukan laporan ngawur hasil sekali jalan.",
        "cocok": "Kamu yang sering riset topik berat dan mau laporan rapi tanpa kehilangan kendali.",
    },
    {
        "name": "Besty0728/Unity-Skills",
        "stars": "2RB",
        "stars_int": 1978,
        "forks": 178,
        "language": "C#",
        "license": "MIT",
        "updated": "2026-11-29",
        "shortlink": "https://s.peka.ai.id/7u1YqW",
        "desc": "Unity Skills itu skill automasi AI yang dirancang khusus buat Unity. Isinya ngajarin agent kamu cara kerja di proyek game Unity, dari nulis script, ngatur scene, sampai ngetes fitur di dalam engine. Kamu tinggal pasang skill-nya, terus agent kamu ngerti struktur proyek Unity dan bisa bantu tugas yang biasanya makan waktu lama. Cocok buat game dev solo atau tim kecil yang mau ngoding game lebih cepat tanpa kehilangan kendali. Hasilnya workflow Unity kamu lebih kencang, dan agent jadi partner ngoding yang ngerti dunia game.",
        "cocok": "Kamu yang bikin game di Unity dan mau agent yang ngerti cara kerja engine-nya.",
    },
]

spec = {
    "agent": "OPENCODE",
    "next": "ANTIGRAVITY",
    "episode": 40,
    "repos": [
        {"name": r["name"], "stars": r["stars"], "desc": r["desc"],
         "cocok": r["cocok"], "shortlink": r["shortlink"]} for r in REPOS
    ],
    "out_dir": "/home/hatch/workspace/peka-content/spill/out/2026-11-29/carousel",
}
blob = json.dumps(spec, ensure_ascii=False)
assert "\u2014" not in blob and "\u2013" not in blob, "dash terlarang di spec"
with open(f"{OUT}/spec.json", "w") as fh:
    json.dump(spec, fh, ensure_ascii=False, indent=1)
print("spec.json written")

# tools.json entries (cek duplikat by name dulu)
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
        "category": "OpenCode",
        "agent": "OpenCode",
        "edition": 40,
        "edition_label": "Edisi #40",
        "date": "2026-11-29",
        "blog": SLUG,
        "tags": ["OpenCode", "Skill", r["language"]],
        "origin": "SPILL",
    })
    added += 1
blob2 = json.dumps(t, ensure_ascii=False)
assert "\u2014" not in blob2 and "\u2013" not in blob2, "dash terlarang di tools"
with open(TOOLS, "w") as fh:
    json.dump(t, fh, ensure_ascii=False, indent=1)
print(f"tools.json: {added} ditambah, total {len(t['tools'])}")
