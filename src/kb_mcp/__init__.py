"""kb_mcp — KB-Nativo 的 MCP server：把知识库暴露为标准 MCP tools。

传输：streamable-http 单端点（SSE 流内含）；鉴权：Authorization Bearer
（每消费者独立 token，见 auth.parse_tokens）。工具实现见 tools.py，
FastMCP 装配见 server.py，入口见 __main__.py。
"""
