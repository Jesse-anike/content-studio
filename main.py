from __future__ import annotations
import argparse,re,json
from pathlib import Path
from ai_client import complete
def brief(text: str) -> dict:
 sentences=[x.strip() for x in re.split(r"(?<=[.!?])\s+",text.strip()) if x.strip()]
 return {"word_count":len(text.split()),"key_points":sentences[:5],"source_excerpt":text[:600]}
def repurpose(text: str,audience="general readers") -> str:
 prompt=("Repurpose the source into three clearly separated drafts: LinkedIn post, 5-part X thread, and 30-second vertical-video script. Audience: "+audience+". Keep names, dates, metrics and claims faithful to the source. Do not invent proof or results.\n\nSOURCE:\n"+text)
 return complete(prompt,"You are an editorial content strategist. Preserve factual accuracy and avoid clickbait.")
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); b=s.add_parser("brief"); b.add_argument("file"); r=s.add_parser("repurpose"); r.add_argument("file"); r.add_argument("--ai",action="store_true"); r.add_argument("--audience",default="general readers"); a=p.parse_args(); text=Path(a.file).read_text()
 if a.cmd=="brief": print(json.dumps(brief(text),indent=2))
 else:
  if not a.ai: p.error("Use --ai to generate channel drafts")
  print(repurpose(text,a.audience))
if __name__=="__main__":main()
