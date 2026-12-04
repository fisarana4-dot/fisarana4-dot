import sys,nx_dedup as d,nx_ledger as l
if len(sys.argv)<4:
 print("usage: dedup <in> <out>"); sys.exit(1)
cmd,a,b=sys.argv[1],sys.argv[2],sys.argv[3]
if cmd=="dedup":
 ih=l.digest_bytes(open(a,"rb").read())
 n,oh=d.safe_clean(a,b)
 r=l.record_run("runs.jsonl","dedup",ih,oh,{"rows":n})
 print(n,oh,r["ts"])
