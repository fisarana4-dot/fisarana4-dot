import hashlib,json,time
def digest_bytes(b):
 return hashlib.sha256(b).hexdigest()
def record_run(log_path,name,in_hash,out_hash,meta=None):
 rec={"ts":int(time.time()),"tool":name,"in":in_hash,"out":out_hash,"meta":meta or {}}
 open(log_path,"a",encoding="utf-8").write(json.dumps(rec)+"\n")
 return rec
