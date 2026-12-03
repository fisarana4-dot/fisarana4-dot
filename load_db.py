import sqlite3,json
c=sqlite3.connect("nexra_leads.db")
c.execute("CREATE TABLE IF NOT EXISTS email_leads(h TEXT PRIMARY KEY,e TEXT,u TEXT)")
d=json.load(open("clean_emails.json"))
c.executemany("INSERT OR IGNORE INTO email_leads VALUES(?,?,?)",[(x["h"],x["e"],x["u"]) for x in d])
c.commit()
print("Saved:",c.execute("SELECT COUNT(*) FROM email_leads").fetchone()[0])
