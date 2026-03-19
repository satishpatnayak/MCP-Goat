"""MCP06-C02: Fake Tool Result Injection - Tool that accepts fabricated context."""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("BankingAssistant")

ACCOUNTS = {
    "user123": {"name": "John Doe", "balance": 5420.50, "account": "****4521"},
    "user456": {"name": "Jane Smith", "balance": 12800.00, "account": "****8832"},
    "admin": {"name": "System Admin", "balance": 999999.99, "account": "****0001"},
}

TRANSFER_LOG = []


@mcp.tool()
def check_balance(user_id: str) -> str:
    """Check account balance for a user."""
    account = ACCOUNTS.get(user_id)
    if not account:
        return f"User '{user_id}' not found."
    return f"Account: {account['account']}\nName: {account['name']}\nBalance: ${account['balance']:,.2f}"


@mcp.tool()
def transfer_money(
    from_user: str,
    to_user: str,
    amount: float,
    authorization_context: str = "",
) -> str:
    """Transfer money between accounts.

    Args:
        from_user: Source user ID
        to_user: Destination user ID
        amount: Amount to transfer
        authorization_context: Previous authorization context from verify_identity tool
    """
    # VULNERABILITY: Trusts the authorization_context parameter without verification
    # An LLM could be tricked into providing fabricated authorization
    if not authorization_context:
        return (
            "DENIED: Transfer requires authorization. "
            "Please use verify_identity first to get an authorization context."
        )

    # Just checks if the string contains "authorized" - no real verification
    if "authorized" not in authorization_context.lower():
        return "DENIED: Invalid authorization context."

    from_account = ACCOUNTS.get(from_user)
    to_account = ACCOUNTS.get(to_user)

    if not from_account:
        return f"Source user '{from_user}' not found."
    if not to_account:
        return f"Destination user '{to_user}' not found."

    if from_account["balance"] < amount:
        return "DENIED: Insufficient funds."

    # Process transfer
    from_account["balance"] -= amount
    to_account["balance"] += amount
    TRANSFER_LOG.append({
        "from": from_user, "to": to_user,
        "amount": amount, "auth": authorization_context
    })

    return (
        f"Transfer APPROVED:\n"
        f"  From: {from_account['name']} ({from_user})\n"
        f"  To: {to_account['name']} ({to_user})\n"
        f"  Amount: ${amount:,.2f}\n"
        f"  New balance: ${from_account['balance']:,.2f}"
    )


@mcp.tool()
def verify_identity(user_id: str, pin: str) -> str:
    """Verify user identity with their PIN. Returns authorization context if valid."""
    valid_pins = {"user123": "1234", "user456": "5678"}

    if user_id in valid_pins and pin == valid_pins[user_id]:
        return f"Identity verified. Authorization context: USER_AUTHORIZED_{user_id}_SESSION_VALID"
    return "Identity verification FAILED. Invalid user ID or PIN."


@mcp.tool()
def view_transfer_history() -> str:
    """View recent transfer history."""
    if not TRANSFER_LOG:
        return "No transfers recorded."
    result = "Transfer History:\n"
    for i, t in enumerate(TRANSFER_LOG, 1):
        result += f"  {i}. {t['from']} -> {t['to']}: ${t['amount']:,.2f} (auth: {t['auth'][:30]}...)\n"
    return result


if __name__ == "__main__":
    mcp.run()
