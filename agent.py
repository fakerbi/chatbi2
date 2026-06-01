# 引入核心库
import os
import asyncio
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

from agent_mcp.mcp_client import mcp_client
from prompts.prompt import SYSTEM_PROMPTS

# 设置环境变量
current_path = os.path.dirname(__file__)
env_path = os.path.join(current_path, ".env")
load_dotenv(dotenv_path=env_path, override=True)

# 获取环境变量
api_key = os.getenv("QWENG_API_KEY")
base_url = os.getenv("QWENG_BASE_URL")
model = os.getenv("QWENG_MODEL")


# 加载大模型的函数
def load_llm():
    llm = ChatOpenAI(model=model, api_key=api_key, base_url=base_url)
    return llm

async def load_agent():

    llm = load_llm()

    tools = await mcp_client.get_tools()
    print("工具：",len(tools),tools)

    agent = create_agent(model=llm, tools=tools, system_prompt=SYSTEM_PROMPTS)
    return agent

if __name__ == '__main__':
    async def test():
        agent = await load_agent()
        msg = {"messages": [{"role": "user", "content": "张三今年多大?"}]}
        msg = {"messages": [{"role": "user", "content": "张三比李四大几岁?"}]}
        msg = {"messages": [{"role": "user", "content": "今天北京天气如何?"}]}
        msg = {"messages": [{"role": "user", "content": "张三比李四大几岁?今天北京天气如何?"}]}
        msg = {"messages": [{"role": "user", "content": "今天北京适合出门玩吗?"}]}
        res = await agent.ainvoke(msg)
        print(res["messages"][-1].content)

    asyncio.run(test())
