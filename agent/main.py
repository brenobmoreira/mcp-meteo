import asyncio
from fastmcp import Client

# EXAMPLE ONLY TO TEST THE MCP WORKING

client = Client("http://localhost:8000/mcp")

async def call_tool(latitude: float, longitude: float, timezone: str):
    async with client:
        result = await client.call_tool("get_winds_hourly", {"latitude": latitude, "longitude": longitude, "timezone": timezone})
        print(result)

asyncio.run(call_tool(-27.597, -48.549, "America/Sao_Paulo"))