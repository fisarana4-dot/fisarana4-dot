import urllib.request as u,re,json,hashlib as h
r=[];h_ua={"User-Agent":"Mozilla/5.0"}
for l in open("urls.txt"):
 try:
  t=u.urlopen(u.Request(l.strip(),headers=h_ua),timeout=8).read().decode("u8","ig")
  for e in set(re.findall(r"[\w.+-]+@[\w-]+\.[a-zA-Z]{2,}",t)):
   r.append({"u":l.strip(),"e":e,"h":h.sha256(e.encode()).hexdigest()[:16]})
 except Exception as x:print("Err:",x)
json.dump(r,open("emails.json","w"),indent=2);print("Found:",len(r))
