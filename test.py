from mcp.server.fastmcp import FastMCP

mcp = FastMCP("hello-server")

@mcp.tool()
def hello(name: str) -> str:
    return f"Hello, {name}!"

print("mcp 安装成功！服务器名称:", mcp.name)