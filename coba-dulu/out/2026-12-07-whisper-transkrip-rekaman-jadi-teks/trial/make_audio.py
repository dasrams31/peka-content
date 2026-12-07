import asyncio, edge_tts
async def main():
    text = open('/home/hatch/workspace/peka-content/coba-dulu/out/2026-12-07-whisper-transkrip-rekaman-jadi-teks/trial/script.txt', encoding='utf-8').read().strip()
    comm = edge_tts.Communicate(text, 'id-ID-ArdiNeural', rate='+0%')
    await comm.save('/home/hatch/workspace/peka-content/coba-dulu/out/2026-12-07-whisper-transkrip-rekaman-jadi-teks/trial/rapat.mp3')
    print('saved rapat.mp3')
asyncio.run(main())
