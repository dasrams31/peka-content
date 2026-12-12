#!/usr/bin/env python3
"""SPILL #52 blog (2026-12-12): copy slides + write blog JSON.
Data verified via GitHub API 2026-12-12. No em/en-dash anywhere.
Usage: build_blog52.py <instagram_url>
"""
import json
import shutil
import sys
from pathlib import Path

OUT = Path("/home/hatch/workspace/peka-content/spill/out/2026-12-12")
IMG = Path("/home/hatch/workspace/peka-content/images")
SLUG = "spill-repo-skill-opencode-edisi-52"
IG_URL = sys.argv[1] if len(sys.argv) > 1 else ""

for i in range(1, 9):
    src = OUT / "carousel" / f"repo-{i:02d}.png"
    dst = IMG / (f"{SLUG}.png" if i == 1 else f"{SLUG}-{i}.png")
    shutil.copy2(src, dst)
    print("copied", dst.name)

spec = json.loads((OUT / "spec.json").read_text())
extra = {
    "agent-sh/agentsys": ("1.035 star, 118 fork, bahasa utama JavaScript, lisensi MIT, terakhir diperbarui 5 Desember 2026",
                          "Pasang paketnya di OpenCode, lalu pilih plugin, agent, atau skill yang paling nyambung sama kerjaan kamu. Mulai dari satu yang paling kepakai, baru tambah yang lain pelan-pelan."),
    "mohak34/opencode-notifier": ("871 star, 90 fork, bahasa utama TypeScript, lisensi MIT, terakhir diperbarui 9 Desember 2026",
                                  "Pasang pluginnya di OpenCode, lalu jalanin tugas panjang seperti biasa. Pindah ke kerjaan lain, dan balik pas notif desktop atau suaranya muncul, entah itu izin, selesai, atau error."),
    "ianjwhite99/opencode-with-claude": ("634 star, 37 fork, bahasa utama JavaScript, lisensi MIT, terakhir diperbarui 13 November 2026",
                                         "Pasang pluginnya di OpenCode, sambungkan langganan Claude Pro atau Max kamu lewat Meridian, lalu pilih model Claude-nya dan kerja seperti biasa di OpenCode."),
    "shekohex/opencode-pty": ("618 star, 68 fork, bahasa utama TypeScript, lisensi MIT, terakhir diperbarui 1 Oktober 2026",
                              "Pasang pluginnya, lalu minta agent jalanin proses background yang kamu butuhin, misalnya server lokal. Agent bisa ngirim input ke proses itu dan baca outputnya dengan filter regex."),
    "ZaxbyHub/opencode-swarm": ("558 star, 65 fork, bahasa utama TypeScript, lisensi MIT, terakhir diperbarui 12 Desember 2026",
                                "Pasang pluginnya, kasih tugas besar ke agent arsitek, lalu biarin dia bagi kerjaan ke agent ahli, penulis kode, dan QA. Kamu pantau hasil review-nya sebelum nerima hasil akhir."),
}

parts = [
    "<p>Edisi ke-52 SPILL Repo Skill giliran OpenCode. Lima repo kali ini semuanya segar, belum pernah tayang di edisi SPILL mana pun. "
    "Ada paket 24 plugin, 49 agent, dan 44 skill; plugin notifikasi biar kamu nggak kelewatan momen agent butuh izin; plugin buat memakai "
    "langganan Claude Pro atau Max di OpenCode; plugin terminal interaktif buat proses background; sampai swarm dengan agent arsitek, "
    "ahli, dan QA. Semuanya open source di bawah lisensi MIT. Semua data di bawah diverifikasi langsung dari GitHub pada 12 Desember 2026.</p>"
]
for idx, r in enumerate(spec["repos"], 1):
    spek, cara = extra[r["name"]]
    code = r["shortlink"].rsplit("/", 1)[-1]
    cocok = r["cocok"]
    if cocok.startswith("Buat "):
        cocok = cocok[5:]
    cocok = cocok[0].lower() + cocok[1:]
    parts.append(f"<h3>{idx}. {r['name']}</h3>")
    parts.append(f'<p>Repo: <a href="{r["shortlink"]}">s.peka.ai.id/{code}</a></p>')
    parts.append(f"<p>{r['desc']}</p>")
    parts.append(f"<p>Cara pakainya: {cara}</p>")
    parts.append(f"<p>SPEK: {spek}.</p>")
    parts.append(f"<p>Cocok buat: {cocok}</p>")
parts.append(
    "<p>Itu dia lima repo OpenCode edisi #52. Kalau kamu cuma mau coba satu, mulai dari opencode-notifier: pasang pluginnya, "
    "jalanin tugas panjang, lalu pindah kerjaan lain sampe notifnya muncul. Edisi besok giliran ANTIGRAVITY, tayang jam 21:30. "
    "Semua skill dari semua edisi bisa dicari di tools.peka.ai.id.</p>"
)
body = "".join(parts)
assert "\u2014" not in body and "\u2013" not in body, "dash found in body"

doc = {
    "slug": SLUG,
    "title": "Spill Repo Skill OpenCode Edisi #52: Notif Pas Agent Butuh Izin, Langganan Claude di OpenCode, sampai Swarm Arsitek",
    "date": "2026-12-12",
    "datetime": "2026-12-12 21:30",
    "excerpt": "Lima repo OpenCode: paket 44 skill, notifikasi desktop pas agent butuh izin, langganan Claude di OpenCode, terminal interaktif, sampai swarm arsitek dan QA.",
    "image": f"{SLUG}.png",
    "images": [f"{SLUG}.png"] + [f"{SLUG}-{i}.png" for i in range(2, 9)],
    "body_html": body,
    "tags": ["AI Agent", "OpenCode"],
    "links": {
        "threads": "https://www.threads.com/@peka.ai.id/post/Dg2jWv8DufS",
        "facebook": "",
        "instagram": IG_URL,
    },
}
blog_path = Path(f"/home/hatch/workspace/peka-content/blog/{SLUG}.json")
blog_path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")
print("saved", blog_path, "body chars:", len(body))
