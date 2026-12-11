import asyncio, edge_tts
OUT = "/home/hatch/workspace/peka-content/coba-dulu/out/2026-12-11-vocalremover-pisah-vokal-lagu/trial"
async def main():
    text = open(f"{OUT}/script.txt", encoding="utf-8").read().strip()
    comm = edge_tts.Communicate(text, "id-ID-ArdiNeural", rate="+0%")
    await comm.save(f"{OUT}/vokal.mp3")
    print("saved vokal.mp3")
asyncio.run(main())
