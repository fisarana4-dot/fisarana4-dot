import csv,hashlib,re,sqlite3,urllib.request
def state_hash(txt): return hashlib.sha256(txt.strip().encode()).hexdigest()[:16]
def parse_price(html):
 m=re.search(r"[\$£€]\s?([0-9]+(?:\.[0-9]{1,2})?)",html or "")
 return float(m.group(1)) if m else 0.0
def init_watch(p="nexra_watch.db"):
 c=sqlite3.connect(p); c.execute("CREATE TABLE IF NOT EXISTS items(id TEXT PRIMARY KEY,url TEXT,price REAL,h TEXT)"); c.commit(); return c
def pct_change(old_p,new_p):
 return round(((new_p-old_p)/old_p)*100,2) if old_p>0 else 0.0
def record_item(c,iid,url,price,raw_txt):
 h=state_hash(raw_txt)
 row=c.execute("SELECT price,h FROM items WHERE id=?",(iid,)).fetchone()
 c.execute("INSERT OR REPLACE INTO items(id,url,price,h) VALUES(?,?,?,?)",(iid,url,price,h)); c.commit()
 return (row[0],price,pct_change(row[0],price),row[1]!=h) if row else (None,price,0.0,True)
def write_delta_csv(deltas,out="delta_report.csv"):
 w=csv.writer(open(out,"w",newline=""))
 w.writerow(["id","url","old_price","new_price","pct_change","changed"])
 [w.writerow([i,u,o,n,p,ch]) for i,u,o,n,p,ch in deltas if ch]
 return out
def export_items(c,out="delta_report.csv"):
 rows=c.execute("SELECT id,url,price FROM items").fetchall()
 csv.writer(open(out,"w",newline="")).writerows([["id","url","price"]]+list(rows))
import re
def clean_price(v):
 m=re.search(r"-?\d+(?:\.\d+)?",str(v).replace(",",""))
 return float(m.group()) if m else None
