import urllib.request as u,nx_watch as w
def ping(url): return u.urlopen(url,timeout=8).read().decode()
def check_api(c,aid,url):
 raw=ping(url)
 return w.record_item(c,aid,url,0.0,raw)
import hashlib,json,urllib.request
def payload_hash(raw):
 s=raw.decode("utf-8","replace") if isinstance(raw,bytes) else str(raw or "")
 return hashlib.sha256(s.strip().encode()).hexdigest()[:16]
def safe_json(url,timeout=5):
 try:
  data=urllib.request.urlopen(url,timeout=timeout).read()
  return {"ok":True,"data":json.loads(data),"hash":payload_hash(data)}
 except Exception as e:
  return {"ok":False,"error":str(e)[:80],"hash":None}
