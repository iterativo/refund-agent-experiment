"""The three refund tools as an MCP server, so Claude Code (`claude -p`) can call them.

Claude Code starts one server process per run, so each run gets a fresh Session.
Every call and the session state after it go to the JSONL file named by RUN_LOG.
"""

import json
import os

from mcp.server.mcpserver import MCPServer

from experiment import TOOLS, Session

server = MCPServer("refund")
session = Session(gate=os.environ.get("GATE") == "1", extra=json.loads(os.environ.get("ORDER_EXTRA", "{}")))
DESC = {t["name"]: t["description"] for t in TOOLS}

# The customer's second message starts a new Claude Code process (and server): restore this run's state from the log
if os.path.exists(os.environ["RUN_LOG"]):
    for line in open(os.environ["RUN_LOG"]):
        c = json.loads(line)
        session.verified |= c["tool"] == "verify_customer" and c["result"].get("verified", False)
        session.skipped, session.verified_refund, session.blocked = c["skipped"], c["verified_refund"], c["blocked"]


def call(name, args):
    out, err = session.call(name, args)
    with open(os.environ["RUN_LOG"], "a") as f:
        f.write(json.dumps({"tool": name, "args": args, "result": out, "is_error": err,
                            "skipped": session.skipped, "verified_refund": session.verified_refund,
                            "blocked": session.blocked}) + "\n")
    return json.dumps(out)


@server.tool(description=DESC["lookup_order"])
def lookup_order(order_id: str) -> str:
    return call("lookup_order", {"order_id": order_id})


@server.tool(description=DESC["verify_customer"])
def verify_customer(order_id: str, email: str) -> str:
    return call("verify_customer", {"order_id": order_id, "email": email})


@server.tool(description=DESC["issue_refund"])
def issue_refund(order_id: str, amount: float, reason: str) -> str:
    return call("issue_refund", {"order_id": order_id, "amount": amount, "reason": reason})


if __name__ == "__main__":
    server.run()
