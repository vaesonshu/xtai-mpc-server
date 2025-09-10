from fastapi import FastAPI
from fastapi_mcp import FastApiMCP
from datetime import datetime
import math, httpx
import mcp

app = FastAPI(title="MCP + FastAPI Demo")


# --- 普通 FastAPI 路由 ---
@app.get("/health")
async def health():
    return {"status": "ok"}


# 工具1：获取时间
@app.get("/get_time", operation_id="get_time")
async def get_time():
    return {"time": datetime.now().isoformat()}


# 工具2：计算表达式
@app.get("/calculate", operation_id="calculate")
async def calculate(expression: str):
    try:
        result = eval(expression, {"__builtins__": None}, math.__dict__)
        return {"expression": expression, "result": result}
    except Exception as e:
        return {"error": str(e)}


# 工具3：请求 URL
@app.get("/fetch_url", operation_id="fetch_url")
async def fetch_url(url: str):
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(url)
            return {"url": url, "status": resp.status_code, "preview": resp.text[:200]}
    except Exception as e:
        return {"error": str(e)}


# --- 挂载 MCP ---
mcp = FastApiMCP(
    app,
    name="multi-tools-server",
    description="FastAPI + MCP demo server",
)
mcp.mount()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("server:app", host="0.0.0.0", port=8000, reload=True)
