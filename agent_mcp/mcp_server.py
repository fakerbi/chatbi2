# 引入创建mcpserver服务的工具类
from  fastmcp import FastMCP
# 引入网络请求工具库
import requests

# 创建mcp服务器对象
mcp=FastMCP("标题:我自己的一个给智能体使用的mcp服务","描述:xxxxxx")

# 配置mcp服务器提供的工具
@mcp.tool
def get_age(name:str):
    """
     这是一个通过姓名查找年龄的工具函数
     参数:
        - name:字符串,传入的姓名信息
    返回:
        年龄相关信息
    """
    print("获取年龄信息的工具函数被调用了....")
    data=[{"name":"张三","age":18},
          {"name":"李四","age":19},
          {"name":"王五", "age": 20}
          ]
    for item in data:
        if name == item["name"]:
            return f"{name}的年龄是{item["age"]}岁"
    else:
        return "没有找到该用户"
# print(get_age("李四"))


# 给智能体提供的工具函数
@mcp.tool
def get_weather(city:str):
    """
     这是一个通过城市名称获取天气的工具函数
     参数:
        - city:字符串,传入的城市名称
    返回:
        天气相关信息
    """
    print("获取天气信息的工具函数被调起了....")
    # data=[{"city":"上海","weather":"晴天"},
    #       {"city":"北京","weather":"暴雨"},
    #       {"city":"广州","weather":"雨天"}
    #       ]
    # for item in data:
    #     if item["city"] in city:
    #         return f"{city}的天气是{item['weather']}"
    # else:
    #     return "没有找到该城市"

    # 心知天气-实况天气api
    url = f"https://api.seniverse.com/v3/weather/now.json?key=S6ii6w79kynhSFELL&location={city}"
    # 请求url获取天气实况信息
    res = requests.get(url)
    # print(res.json())
    return str(res.json())

if __name__ == '__main__':
    print("启动mcp服务器: htt://localhost:8081/mcp")
    mcp.run(transport="streamable-http",port=8081)