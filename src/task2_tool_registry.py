"""Task 2: Tool registry with safe execution and stop conditions."""
from __future__ import annotations

import ast
import json
import operator
from typing import Any, Callable

MAX_ITERATIONS = 15
FINAL_ANSWER_MARKER = "Final Answer"
ERROR_STOP = True

# Small mock dataset; values are illustrative and intentionally offline.
MOCK_SALES = {
    "2026-11": [1200.50, 850.00, 499.50, 2100.00],
    "2026-10": [900.00, 1100.00, 750.25],
    "last_month": [1200.50, 850.00, 499.50, 2100.00],
}
MOCK_KB = {
    "refund": "Refund requests are reviewed against the purchase date and the applicable refund policy.",
    "shipping": "Standard shipping information is available from the order record and carrier status.",
    "agent": "An AI agent observes, decides, acts with tools, and repeats until a stopping condition is met.",
}


def get_sales(month: str) -> dict[str, Any]:
    """Return mock sales records for a month key."""
    if not isinstance(month, str) or not month.strip():
        raise ValueError("missing required argument: month")
    key = month.strip()
    if key not in MOCK_SALES:
        raise ValueError(f"no mock sales data for month: {key}")
    amounts = MOCK_SALES[key]
    return {"month": key, "sales": amounts, "count": len(amounts), "total": round(sum(amounts), 2)}


def search_kb(query: str) -> dict[str, str]:
    """Search a tiny mock knowledge base by keyword."""
    if not isinstance(query, str) or not query.strip():
        raise ValueError("missing required argument: query")
    q = query.strip().lower()
    matches = [value for key, value in MOCK_KB.items() if key in q or q in key]
    return {"query": query, "result": matches[0] if matches else "No matching mock knowledge-base entry."}


_ALLOWED_BINARY = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_ALLOWED_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def _safe_eval(node: ast.AST) -> float | int:
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BINARY:
        left, right = _safe_eval(node.left), _safe_eval(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 10:
            raise ValueError("exponent is too large")
        result = _ALLOWED_BINARY[type(node.op)](left, right)
        if abs(result) > 10**12:
            raise ValueError("result is too large")
        return result
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_UNARY:
        return _ALLOWED_UNARY[type(node.op)](_safe_eval(node.operand))
    raise ValueError("unsupported expression; use numbers and +, -, *, /, //, %, **, parentheses")


def calculate(expression: str) -> dict[str, Any]:
    """Evaluate arithmetic using an AST allowlist; never uses eval()."""
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("missing required argument: expression")
    try:
        tree = ast.parse(expression, mode="eval")
        result = _safe_eval(tree.body)
    except (SyntaxError, ZeroDivisionError) as exc:
        raise ValueError(f"invalid calculation: {exc}") from exc
    return {"expression": expression, "result": result}


def draft_email(to: str, subject: str, body: str) -> dict[str, Any]:
    """Create a mock email draft; no email is sent."""
    required = {"to": to, "subject": subject, "body": body}
    for name, value in required.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"missing required argument: {name}")
    return {"status": "draft_created", "to": to, "subject": subject, "body": body, "sent": False}


# Each registry entry includes the callable, argument names, and approval metadata.
TOOL_REGISTRY: dict[str, dict[str, Any]] = {
    "get_sales": {"function": get_sales, "arguments": ["month"], "requires_approval": False},
    "search_kb": {"function": search_kb, "arguments": ["query"], "requires_approval": False},
    "calculate": {"function": calculate, "arguments": ["expression"], "requires_approval": False},
    "draft_email": {"function": draft_email, "arguments": ["to", "subject", "body"], "requires_approval": True},
}


def execute_tool(name: str, args: dict[str, Any]) -> Any:
    """Validate and execute a registered tool, with clear errors."""
    if name not in TOOL_REGISTRY:
        raise ValueError(f"unknown tool: {name}")
    if not isinstance(args, dict):
        raise TypeError("tool arguments must be a dictionary")
    entry = TOOL_REGISTRY[name]
    missing = [arg for arg in entry["arguments"] if arg not in args]
    if missing:
        raise ValueError(f"missing required argument(s) for {name}: {', '.join(missing)}")
    extra = [arg for arg in args if arg not in entry["arguments"]]
    if extra:
        raise ValueError(f"unexpected argument(s) for {name}: {', '.join(extra)}")
    return entry["function"](**args)


def tool_descriptions() -> list[dict[str, Any]]:
    """Return JSON-schema-style function descriptions suitable for an LLM."""
    descriptions = {
        "get_sales": ("Get mock sales data for a month.", {"month": {"type": "string", "description": "Month key, e.g. 2026-11 or last_month"}}),
        "search_kb": ("Search the mock knowledge base.", {"query": {"type": "string", "description": "Search phrase"}}),
        "calculate": ("Safely calculate an arithmetic expression.", {"expression": {"type": "string", "description": "Arithmetic only; no Python code"}}),
        "draft_email": ("Create a mock email draft; does not send.", {
            "to": {"type": "string"}, "subject": {"type": "string"}, "body": {"type": "string"}}),
    }
    result = []
    for name, entry in TOOL_REGISTRY.items():
        description, properties = descriptions[name]
        result.append({
            "type": "function",
            "function": {
                "name": name,
                "description": description,
                "parameters": {
                    "type": "object",
                    "properties": properties,
                    "required": entry["arguments"],
                    "additionalProperties": False,
                },
                "requires_approval": entry["requires_approval"],
            },
        })
    return result


def main() -> None:
    print("TASK 2 — TOOL REGISTRY")
    demonstrations = [
        ("get_sales", {"month": "last_month"}),
        ("search_kb", {"query": "refund policy"}),
        ("calculate", {"expression": "(1200.50 + 850 + 499.50 + 2100)"}),
        ("draft_email", {"to": "manager@example.com", "subject": "Sales Summary", "body": "Last month's total sales were 4650.00."}),
    ]
    for name, args in demonstrations:
        print(f"execute_tool({name!r}, {args!r}) -> {execute_tool(name, args)}")
    try:
        execute_tool("delete_everything", {})
    except ValueError as exc:
        print(f"execute_tool('delete_everything', {{}}) -> Error: {exc}")
    print(f"\nMAX_ITERATIONS = {MAX_ITERATIONS}")
    print(f"FINAL_ANSWER_MARKER = {FINAL_ANSWER_MARKER!r}")
    print(f"ERROR_STOP = {ERROR_STOP}")
    print("\nTool schemas (JSON):")
    print(json.dumps(tool_descriptions(), indent=2))


if __name__ == "__main__":
    main()
