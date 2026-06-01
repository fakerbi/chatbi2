# 引入创建mcpserver服务的工具类
from  fastmcp import FastMCP
# 引入网络请求工具库
import requests
import pymysql
# 创建mcp服务器对象
mcp=FastMCP("标题:我自己的一个给智能体使用的mcp服务2","描述:xxxxxx")

# 配置mcp服务器提供的工具
@mcp.tool
def get_data_base(sql:str):
    print("获取数据库信息的工具函数被调用了....")
    # 引入mysql操作的框架

    # 创建mysql链接对象
    conn = pymysql.connect(host="localhost", port=3306, user="root", password="root", database="chatbi")
    # 创建操作数据库的工具对象:游标
    curs = conn.cursor()
    # 执行sql语句
    sql = "select * from products limit 1"
    curs.execute(sql)
    res = curs.fetchall()
    print(res)
    # 关闭数据库链接
    curs.close()
    conn.close()
    return "数据库的信息:商品1价格是1999元"


if __name__ == '__main__':
    print("启动mcp服务器: htt://localhost:8082/mcp")
    mcp.run(transport="streamable-http",port=8082)