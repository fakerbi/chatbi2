## Qwen Added Memories
- 项目chatbi2是一个基于LangChain Agent + MCP协议的AI数据分析助手。技术栈包括：前端uni-app聊天界面、FastAPI后端服务器、LangChain Agent智能体、MCP(Multiple Client Protocol)工具服务(天气查询、数据库查询)、通义千问大模型。核心文件：server.py(FastAPI服务器8000端口)、agent.py(LangChain Agent加载)、mcp_server.py(天气查询MCP服务8081端口)、mcp_server2.py(数据库查询MCP服务8082端口)、mcp_client.py(MCP客户端)、prompts/prompt.py(系统提示词)、app3/pages/index/index.vue(uni-app前端)
