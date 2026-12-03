import csv,sqlite3
c=sqlite3.connect("nexra_leads.db")
w=csv.writer(open("ietf_leads.csv","w",newline=""))
w.writerow(["h","e","u"])
rows=c.execute("SELECT h,e,u FROM email_leads WHERE e LIKE ?",("%@ietf.org",))
w.writerows(rows)
