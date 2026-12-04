import urllib.request as u,nx_watch as w
def ping(url): return u.urlopen(url,timeout=8).read().decode()
def check_api(c,aid,url):
 raw=ping(url)
 return w.record_item(c,aid,url,0.0,raw)
