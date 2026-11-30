import psycopg2
conn = psycopg2.connect(host="devmirror.lmfdb.xyz", dbname="lmfdb", user="lmfdb", password="lmfdb", connect_timeout=20)
cur = conn.cursor()
cur.execute("select curve_level, count(*) from modcurve_points where curve_name like 'X0(%%' and degree = 2 group by curve_level order by curve_level")
print(cur.fetchall())
conn.close()
