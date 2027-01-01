#!/usr/bin/env python3
import os,re,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json as _j; BASE=_j.load(open(os.path.join(ROOT,"site.config.json")))["baseUrl"]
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
check("robots derives from config", BASE+"/sitemap.xml" in open(os.path.join(ROOT,"robots.txt")).read())
check("sitemap derives from config", BASE+"/about/" in open(os.path.join(ROOT,"sitemap.xml")).read())
allowed={"hriduan-workspace.github.io","technogalaxy.tech","game-verse.live"}
for route,rel in ROUTES.items():
 html=open(os.path.join(ROOT,rel)).read()
 hosts={h for h in re.findall(r'href="https://([^/"]+)',html)}
 check("outbound allowlist "+route, hosts<=allowed)
check("share uses live URL", "location.href" in open(os.path.join(ROOT,"assets/site.js")).read())
print(len(fails),"failures"); sys.exit(1 if fails else 0)
