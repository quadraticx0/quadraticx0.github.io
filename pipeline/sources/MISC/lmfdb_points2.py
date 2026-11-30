# Cross-check only: LMFDB low-degree points on X_0(N), N = 77, 91, 125, 169 (public mirror).
import psycopg2
conn = psycopg2.connect(host="devmirror.lmfdb.xyz", dbname="lmfdb", user="lmfdb", password="lmfdb", connect_timeout=20)
cur = conn.cursor()
for N in (77, 91, 125, 169):
    cur.execute("select curve_label, curve_name, degree, residue_field, j_field, jinv, cm, isolated, cusp, cardinality, quo_info from modcurve_points where curve_level = %s and curve_name = %s and degree <= 2 order by degree, residue_field, jinv", (N, 'X0(%d)' % N))
    rows = cur.fetchall()
    print('===', N, len(rows))
    for r in rows:
        print(r)
    cur.execute("select distinct curve_label, curve_name from modcurve_points where curve_level = %s limit 30", (N,))
    print(cur.fetchall())
conn.close()
