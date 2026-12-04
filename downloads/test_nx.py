import nx_watch as w,nx_api as a,nx_dedup as d
def test_watch():
 c=w.init_watch(":memory:"); w.record_item(c,"1","u",50,"$50")
 assert w.record_item(c,"1","u",40,"$40")[2]==-20.0
def test_api():
 c=w.init_watch(":memory:"); a.ping=lambda u:"x"; assert a.check_api(c,"1","u")[3]
def test_dedup():
 assert len(d.dedup_rows([["X@y.com"],["x@y.com"]]))==1
