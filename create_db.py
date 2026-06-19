import pymysql

conn = pymysql.connect(host='127.0.0.1', user='root', password='2411', port=3306)
cur = conn.cursor()
cur.execute('CREATE DATABASE IF NOT EXISTS courier_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;')
conn.commit()
conn.close()
print('DB_CREATED')
