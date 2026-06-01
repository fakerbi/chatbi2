# 引入mysql操作的框架
import  pymysql
# 创建mysql链接对象
conn=pymysql.connect(host="localhost",port=3306,user="root",password="root",database="chatbi")
# 创建操作数据库的工具对象:游标
curs=conn.cursor()
# 执行sql语句
sql="select * from products limit 1"
curs.execute(sql)
res=curs.fetchall()
print(res)
# 关闭数据库链接
curs.close()
conn.close()