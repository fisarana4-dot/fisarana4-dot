import os
import hashlib,json,time
def digest_bytes(b):
 return hashlib.sha256(b).hexdigest()
def record_run(log_path,name,in_hash,out_hash,meta=None):
 rec={"ts":int(time.time()),"tool":name,"in":in_hash,"out":out_hash,"meta":meta or {}}
 rec={"ts":int(time.time()),"tool":name,"in":in_hash,"out":out_hash,"meta":meta or {}}
 open(log_path,"a",encoding="utf-8").write(json.dumps(rec)+"\n")
 return rec
def verify_replay(log_path,in_hash,out_hash):
 if not os.path.exists(log_path): return False
 for line in open(log_path,encoding="utf-8"):
  try: r=json.loads(line)
  except Exception: continue
  if r.get("in")==in_hash: return r.get("out")==out_hash
 return False
