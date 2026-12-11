"""Task 1: Agent vs Chat App."""

COMPARISON = [
    ("Execution", "One LLM call per message", "Observe -> decide tool -> act -> observe -> repeat"),
    ("Typical calls", "Usually one call", "Often 5-20 calls for a multi-step task"),
    ("Tools", "Usually responds from prompt/context", "Can select and execute registered tools"),
    ("Control flow", "User directs each turn", "Agent decomposes and advances the task"),
    ("Best suited for", "Explanations, drafting, simple Q&A", "Multi-step work involving external information/actions"),
]

AGENT_BUSINESS_TASKS = [
    "Prepare a monthly sales report by retrieving figures, checking totals, and emailing a manager for approval.",
    "Handle a customer support case by looking up an order, checking policy, and preparing a suitable response.",
    "Coordinate an employee onboarding workflow by checking required documents, creating tasks, and tracking completion.",
]

CHAT_OR_SCRIPT_TASKS = [
    "Answer a straightforward question or explain a concept.",
    "Convert a fixed set of values or calculate a simple deterministic result with a script.",
    "Format text or summarize a short document when no external action or repeated tool use is needed.",
]

REACT_TRACE = [
    ("Thought", "I need the previous month's sales data, then I must calculate the total and prepare an email summary."),
    ("Action", "get_sales(month='previous month')"),
    ("Observation", "The mock sales tool returns the sales records for the requested month."),
    ("Thought", "I should add the returned sales amounts and verify the total."),
    ("Action", "calculate(expression='sum of returned sales amounts')"),
    ("Observation", "The calculator returns the verified total."),
    ("Thought", "I have the total; I can now prepare a concise summary for the manager."),
    ("Action", "draft_email(to='manager@example.com', subject='Last Month Sales Summary', body='...')"),
    ("Observation", "A mock email draft is created; it has not been sent."),
    ("Thought", "The requested summary is prepared. I should stop and report the result."),
    ("Action", "Final Answer"),
    ("Observation", "Report the total and confirm that an email draft was prepared."),
]

REQUIRED_TOOLS = [
    "get_sales(month) â€” retrieve sales records for a month",
    "calculate(expression) â€” safely calculate the total",
    "draft_email(to, subject, body) â€” prepare the email draft",
]

AGENT_RUN_RISKS = [
    "An agent without limits may repeat tool calls and consume excessive time or cost.",
    "A wrong decision can cause incorrect data retrieval or an inappropriate action.",
    "Unrestricted tools may expose private data or modify important business records.",
    "Set iteration limits, validate arguments, require approval for sensitive actions, and stop on errors.",
]


def main():
    print("TASK 1 â€” AGENT VS CHAT APP")
    print("\nComparison")
    print(f"{'Category':<20} | {'Chat app':<35} | Agent")
    print("-" * 105)
    for category, chat, agent in COMPARISON:
        print(f"{category:<20} | {chat:<35} | {agent}")
    print("\n3 business tasks suited to an agent:")
    for item in AGENT_BUSINESS_TASKS:
        print(f"- {item}")
    print("\n3 tasks better suited to chat or a script:")
    for item in CHAT_OR_SCRIPT_TASKS:
        print(f"- {item}")
    print("\nReAct trace â€” Find total sales last month and email manager")
    for kind, detail in REACT_TRACE:
        print(f"{kind}: {detail}")
    print("\nTools needed:")
    for tool in REQUIRED_TOOLS:
        print(f"- {tool}")
    print("\nRisks of an agent running without limits:")
    for risk in AGENT_RUN_RISKS:
        print(f"- {risk}")


if __name__ == "__main__":
    main()

