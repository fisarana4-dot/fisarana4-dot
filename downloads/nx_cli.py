import sys,nx_dedup as d
cmd,a,b=sys.argv[1],sys.argv[2],sys.argv[3]
if cmd=="dedup": print(d.safe_clean(a,b))
