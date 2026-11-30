import json
import sys


TOOL = {
    "name": "week8_status",
    "description": "Return a short message confirming that the Week 8 MCP server works.",
    "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": False},
}

def send(message: dict) -> None:
    print(json.dumps(message), flush=True)

for line in sys.stdin:
    request = json.loads(line)
    method = request.get("method")
    request_id = request.get("id")

    if method == "initialize":
        result = {
            "protocolVersion": request["params"]["protocolVersion"],
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "week8-server", "version": "1.0.0"},
        }
    elif method == "tools/list":
        result = {"tools": [TOOL]}
    elif method == "tools/call" and request["params"]["name"] == TOOL["name"]:
        result = {"content": [{"type": "text", "text": "MCP tool works."}]}
    elif method == "ping":
        result = {}
    else:
        if request_id is None:
            continue
        send({"jsonrpc": "2.0", "id": request_id, "error": {"code": -32601, "message": "Method not found"}})
        continue

    if request_id is not None:
        send({"jsonrpc": "2.0", "id": request_id, "result": result})
