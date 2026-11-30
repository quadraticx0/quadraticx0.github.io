"""NV23: Cremona <-> LMFDB labels, ranks and torsion orders of the quotient curves named in the paper,
from the public LMFDB mirror (needs psycopg2, i.e. run with Sage's python3 without -I)."""
import psycopg2
conn = psycopg2.connect(host="devmirror.lmfdb.xyz", dbname="lmfdb", user="lmfdb", password="lmfdb", connect_timeout=30)
cur = conn.cursor()
cur.execute("""select "Clabel", lmfdb_label, ainvs, rank, torsion from ec_curvedata
               where "Clabel" in ('79a1','83a1','89a1','89b1','101a1','131a1','20a2')
                  or lmfdb_label in ('62.a4','69.a2','94.a2','92.b2','92.a1') order by conductor, lmfdb_label""")
for c, l, a, r, t in cur.fetchall():
    print("Cremona %-6s LMFDB %-7s ainvs %-22s rank %d  #torsion %d" % (c, l, [int(x) for x in a], r, t))
