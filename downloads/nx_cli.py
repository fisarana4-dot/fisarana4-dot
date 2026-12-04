import os,sys,nx_dedup as d,nx_ledger as l
if len(sys.argv)<3:
 print("usage: dedup <in> <out> | verify <in> <out>"); sys.exit(1)
def chk(x):
 if not os.path.exists(x): sys.exit(1)

cmd=sys.argv[1]
if cmd=="dedup" and len(sys.argv)>3:
 a,b=sys.argv[2],sys.argv[3]
 chk(a);chk(b)
 ih=l.digest_bytes(open(a,"rb").read())
 n,oh=d.safe_clean(a,b)
 r=l.record_run("runs.jsonl","dedup",ih,oh,{"rows":n})
 print(n,oh,r["ts"])
elif cmd=="verify" and len(sys.argv)>3:
 a,b=sys.argv[2],sys.argv[3]
 chk(a);chk(b)
 ih=l.digest_bytes(open(a,"rb").read())
 oh=l.digest_bytes(open(b,"rb").read())
 print("OK" if l.verify_replay("runs.jsonl",ih,oh) else "DRIFT")
else:
 print("bad args"); sys.exit(1)
