#!/usr/bin/env python3
"""Synthesize the AWS Free Tier Bansos reel voiceover with Edge TTS.

Voice: id-ID-ArdiNeural (same voice Piko uses). Numbers written out in
words so the TTS reads them naturally. Run with the Piko venv python
(edge-tts lives there):
  ~/workspace/piko-app/venv/bin/python make_narration.py
Writes narration.mp3 next to this script.
"""
import asyncio
import os

import edge_tts

VOICE = "id-ID-ArdiNeural"
TEXT = (
    "AWS ngasih kredit sampai dua ratus dolar, enam bulan. "
    "Seratus dolar langsung masuk pas daftar. "
    "Seratus lagi dari tugas eksplorasi di Console. "
    "Akun tutup sendiri, nggak ditagih."
)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "narration.mp3")


async def main():
    await edge_tts.Communicate(TEXT, VOICE).save(OUT)
    print(f"saved {OUT}")


asyncio.run(main())
