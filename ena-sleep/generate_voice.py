import asyncio, pathlib
import edge_tts
OUT=pathlib.Path("ena-sleep/audio")
OUT.mkdir(parents=True,exist_ok=True)
WORDS={"0":"零","1":"一","2":"二","3":"三","4":"四","5":"五","6":"六","7":"七","8":"八","9":"九","dot":"點","intro":"依恩欸，合約現在的價格是","end":"美元"}
async def main():
 for name,word in WORDS.items():
  await edge_tts.Communicate(word,voice="zh-TW-HsiaoChenNeural",rate="-15%").save(str(OUT/(name+".mp3")))
  print("generated",name,flush=True)
asyncio.run(main())
