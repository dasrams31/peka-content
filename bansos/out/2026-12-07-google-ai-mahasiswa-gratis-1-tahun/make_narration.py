#!/usr/bin/env python3
"""Synthesize the Google AI Mahasiswa Bansos reel voiceover with Edge TTS.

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
    "Google ngasih Google AI Plus gratis satu tahun buat mahasiswa. "
    "Limit Gemini dua kali lipat, storage empat ratus GB. "
    "Verifikasi lewat SheerID, kartu wajib pas daftar. "
    "Klaim sebelum tiga puluh satu Desember."
)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "narration.mp3")


async def main():
    await edge_tts.Communicate(TEXT, VOICE).save(OUT)
    print(f"saved {OUT}")


asyncio.run(main())
