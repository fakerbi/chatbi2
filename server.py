# 创建一个fast_api服务器

#引入核心库
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import StreamingResponse
from agent import load_llm,load_agent

#创建一个服务器对象
app=FastAPI()

#跨域访问配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#配置静态资源访问路径
# localhost代表的是本机的ip地址
# http://localhost:8000/static 相当于访问的 服务器电脑里面的static文件夹内部
# http://localhost:8000/static/index.html 相当于访问的 C:/Users/JYL/Desktop/chatbi/static/index.html
app.mount("/static",StaticFiles(directory="static"),name="static")

# 服务器网址: http://localhost:8000/chat_agent?q=你好
@app.get("/chat_agent")
async def chat_agent(q:str):
    print("客户端发送的数据:", q)
    #创建智能体对象
    agent=await load_agent()
    # 给智能体输入的数据
    msg = {"messages": [{"role": "user", "content":q}]}
    # 智能体运行完成任务
    res = await agent.ainvoke(msg)
    # 结果
    print("智能体的推理结果",res["messages"][-1].content)
    return res["messages"][-1].content


if __name__ == '__main__':
    import uvicorn#帮我们启动服务器,可以在修改代码后,自动重启
    uvicorn.run("server:app",host="0.0.0.0",port=8000,reload=True)