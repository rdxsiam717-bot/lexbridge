#!/usr/bin/env python3
import os,re,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE="https://rdxsiam717-bot.github.io/lexbridge"
ROUTES={"/":"index.html","/practice-areas/":"practice-areas/index.html","/about/":"about/index.html","/contact/":"contact/index.html"}
fails=[]
def check(n,c):
 print(("PASS " if c else "FAIL ")+n)
 if not c: fails.append(n)
for route,rel in ROUTES.items():
 html=open(os.path.join(ROOT,rel)).read()
 check("canonical "+route, BASE+route in html)
 check("gate "+route, "Qualified lawyer gate" in html)
 check("comma rule "+route, not re.search(r",\s+(and|or|but)\b", re.sub(r"<[^>]+>"," ",html)))
 check("no invented offices "+route, "London" not in html)
home=open(os.path.join(ROOT,"index.html")).read()
for frag in ["Counsel with","structure.","Book consultation","Client portal","Insights","colonnade"]:
 check("concept "+frag, frag in home)
check("six columns", home.count('class="no"')==6)
css=open(os.path.join(ROOT,"assets/site.css")).read()
for bp in ["max-width:560px","max-width:860px","max-width:1420px","min-width:1900px"]:
 check("breakpoint "+bp, bp in css)
print(len(fails),"failures"); sys.exit(1 if fails else 0)
