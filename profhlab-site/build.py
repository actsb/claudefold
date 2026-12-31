#!/usr/bin/env python3
"""Source of truth: data.py + data2.py. `python3 build.py` writes data.json and runs site.js, which writes every page to out/.
Prices older than 30 days before ASOF lose their call automatically ("Price needs a recheck")."""
import json,os,subprocess
import data as d
h=os.path.dirname(os.path.abspath(__file__))
for p in d.PAGES: p.pop('tease',None);p.pop('own',None)
for p in d.SINGLES: p.pop('cmp',None)
import images,videos
images.apply([i for p in d.PAGES for i in p['items']]+d.SINGLES,d.PAGES)
json.dump(dict(asof=d.ASOF,checked=d.CHECKED_US,built=d.BUILT,pages=d.PAGES,singles=d.SINGLES,refs=d.REFS,off=d.OFF,shorts=videos.SHORTS,long=videos.LONG,on=videos.ON,tilecred=images.TILECRED),open(h+'/data.json','w'),ensure_ascii=False,separators=(',',':'))
subprocess.run(['node',h+'/site.js'],check=True)
