import pymysql
conn = pymysql.connect(host = 'localhost', user = 'ubuntu', password = '12345678', db = 'shopping_db')
cur = conn.cursor()
cur.execute("select * from customer")
rows = cur.fetchall()   #fetchone() 반복
print(rows)
conn.commit()
conn.close()
