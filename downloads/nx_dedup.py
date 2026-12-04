import csv,hashlib
def norm(e): return (e or "").strip().lower()
def dedup_rows(rows):
 seen,out=set(),[]
 for r in rows:
  k=hashlib.sha256(norm(r[0]).encode()).hexdigest()[:12]
  if norm(r[0]) and k not in seen: seen.add(k); out.append(r+[k])
 return out
def clean_csv(inp,out):
 r=list(csv.reader(open(inp)))
 csv.writer(open(out,"w",newline="")).writerows(dedup_rows(r))
def audit_hash(text):
 return hashlib.sha256(text.encode()).hexdigest()[:16]
def safe_clean(inp,out):
 rows=[r for r in csv.reader(open(inp,encoding="utf-8",errors="ignore")) if any(x.strip() for x in r)]
 c=dedup_rows(rows)
 csv.writer(open(out,"w",newline="",encoding="utf-8")).writerows(c)
 return len(c),audit_hash(str(c))
