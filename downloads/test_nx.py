import nx_watch as w,nx_api as a,nx_dedup as d
def test_watch():
 c=w.init_watch(":memory:"); w.record_item(c,"1","u",50,"$50")
 assert w.record_item(c,"1","u",40,"$40")[2]==-20.0
def test_api():
 c=w.init_watch(":memory:"); a.ping=lambda u:"x"; assert a.check_api(c,"1","u")[3]
def test_dedup():
 assert len(d.dedup_rows([["X@y.com"],["x@y.com"]]))==1
def test_safe(tmp_path):
 p=tmp_path/"in.csv"; p.write_text("A@b.com\na@b.com\n")
 o=tmp_path/"out.csv"; n,h=d.safe_clean(str(p),str(o)); assert n==1 and len(h)==16
def test_price():
 assert w.clean_price("$1,299.50")==1299.5
 assert w.clean_price("N/A") is None
def test_api_guard():
 h=a.payload_hash(b"not-json{")
 assert len(h)==16 and a.safe_json("http://127.0.0.1:9")["ok"] is False
import nx_ledger as l
def test_ledger(tmp_path):
 p=tmp_path/"run.jsonl"
 r=l.record_run(str(p),"dedup","a1","b2",{"rows":2})
 assert r["out"]=="b2" and p.exists()
def test_replay(tmp_path):
 p=tmp_path/"r.jsonl"
 l.record_run(str(p),"dedup","h1","h2")
 assert l.verify_replay(str(p),"h1","h2") is True
def test_replay_safe(tmp_path):
 p=tmp_path/"bad.jsonl"
 assert l.verify_replay(str(p),"a","b") is False
 p.write_text("{bad\n{\"in\":\"a\",\"out\":\"b\"}\n")
 assert l.verify_replay(str(p),"a","b") is True
import subprocess as sp, sys
def test_cli():
 r=sp.run([sys.executable,"nx_cli.py","verify","x.csv","y.csv"],capture_output=True,text=True)
 assert r.returncode==1 and "Traceback" not in r.stderr
