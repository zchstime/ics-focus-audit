import argparse, re
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

def unfold(text): return re.sub(r"\r?\n[ \t]","",text).splitlines()
def parse_dt(value):
 value=value.split(":",1)[-1]; formats=["%Y%m%dT%H%M%SZ","%Y%m%dT%H%M%S","%Y%m%dT%H%M","%Y%m%d"]
 for fmt in formats:
  try: return datetime.strptime(value,fmt)
  except ValueError: pass
 raise ValueError(f"unsupported date: {value}")
def events(path):
 current=None; out=[]
 for line in unfold(Path(path).read_text(errors="replace")):
  if line=="BEGIN:VEVENT": current={}
  elif line=="END:VEVENT" and current:
   if "DTSTART" in current and "DTEND" in current: out.append(current)
   current=None
  elif current is not None and ":" in line:
   key,value=line.split(":",1); current[key.split(";",1)[0]]=value
 for e in out: e["start"]=parse_dt(e.pop("DTSTART")); e["end"]=parse_dt(e.pop("DTEND")); e["summary"]=e.get("SUMMARY","Untitled")
 return out
def count_streaks(group):
 # A streak is a maximal run of at least two consecutive meetings.
 streaks=0
 in_streak=False
 for previous, current in zip(group, group[1:]):
  gap=current["start"]-previous["end"]
  close=timedelta(0)<=gap<timedelta(minutes=10)
  if close and not in_streak:
   streaks+=1
  in_streak=close
 return streaks

def analyze(items):
 days=defaultdict(list)
 for e in items: days[e["start"].date()].append(e)
 minutes=sum(max(0,int((e["end"]-e["start"]).total_seconds()/60)) for e in items); short=sum((e["end"]-e["start"])<=timedelta(minutes=30) for e in items); gaps=[]
 for day,group in days.items():
  group.sort(key=lambda x:x["start"]); gaps += [int((b["start"]-a["end"]).total_seconds()/60) for a,b in zip(group,group[1:]) if b["start"]>=a["end"]]
 streaks=sum(count_streaks(group) for group in days.values())
 return {"streaks":streaks,"events":len(items),"minutes":minutes,"days":len(days),"short":short,"focus_gaps":sum(g>=90 for g in gaps),"median_gap":sorted(gaps)[len(gaps)//2] if gaps else None}
def markdown(x): return f"# Calendar Focus Audit\n\n- Events: **{x['events']}**\n- Meeting time: **{x['minutes']/60:.1f} hours**\n- Back-to-back streaks (gap <10 min): **{x['streaks']}**\n- Short meetings (≤30 min): **{x['short']}**\n- Focus gaps (≥90 min): **{x['focus_gaps']}**\n- Median between-event gap: **{x['median_gap'] if x['median_gap'] is not None else 'n/a'} minutes**\n"
def main(argv=None):
 p=argparse.ArgumentParser(description="Analyze an ICS export for meeting load and focus gaps"); p.add_argument("ics"); p.add_argument("--output")
 a=p.parse_args(argv); text=markdown(analyze(events(a.ics))); Path(a.output).write_text(text) if a.output else print(text)
if __name__=="__main__": main()
