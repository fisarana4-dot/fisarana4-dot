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
