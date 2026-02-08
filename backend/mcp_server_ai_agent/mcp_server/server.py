from mcp.server import Server
from mcp.types import CallToolResult, TextContent

# Initialize the MCP server
server = Server("todo-mcp-server")

# Import the tools implementation
from .tools import (
    handle_add_task,
    handle_list_tasks,
    handle_complete_task,
    handle_delete_task,
    handle_update_task
)

# Register the tools with the server
server.call_tool.register("add_task")(handle_add_task)
server.call_tool.register("list_tasks")(handle_list_tasks)
server.call_tool.register("complete_task")(handle_complete_task)
server.call_tool.register("delete_task")(handle_delete_task)
server.call_tool.register("update_task")(handle_update_task)