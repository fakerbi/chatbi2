from langchain_mcp_adapters.client import MultiServerMCPClient

mcp_client = MultiServerMCPClient({
    "my-mcp-server": {
        "url": "http://localhost:8081/mcp",
        "transport": "streamable_http"
    },
    "my-mcp-server2": {
        "url": "http://localhost:8082/mcp",
        "transport": "streamable_http"
    },
    "my-12306-mcp-server": {
        "url": "http://localhost:8083/mcp",
        "transport": "streamable_http"
    }
})