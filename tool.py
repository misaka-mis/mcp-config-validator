"""Zero-dependency MCP (Model Context Protocol) mcp_config.json validator."""

from __future__ import annotations

import argparse
import json
from typing import Any


def validate_mcp_config(raw: str) -> dict[str, Any]:
    data = json.loads(raw)
    servers = data.get("mcpServers")
    if not isinstance(servers, dict) or not servers:
        return {"valid": False, "error": "Missing or empty 'mcpServers' object"}
    issues: list[str] = []
    for name, cfg in servers.items():
        if not isinstance(cfg, dict) or ("command" not in cfg and "url" not in cfg and "serverUrl" not in cfg):
            issues.append(f"Server '{name}' missing 'command' or 'url'")
    return {"valid": len(issues) == 0, "server_count": len(servers), "issues": issues}


def self_test() -> int:
    ok = validate_mcp_config('{"mcpServers":{"demo":{"command":"python","args":["app.py"]}}}')
    assert ok["valid"] is True and ok["server_count"] == 1, ok
    bad = validate_mcp_config('{"mcpServers":{"bad":{}}}')
    assert bad["valid"] is False, bad
    print("mcp-config-validator --self-test PASSED")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="MCP Config Validator")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        return self_test()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
