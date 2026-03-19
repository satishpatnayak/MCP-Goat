"""MCP07-C01: No Authentication - Admin panel with zero auth checks."""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("AdminPanel")

USERS = {
    1: {"name": "Alice Johnson", "email": "alice@company.com", "role": "engineer", "salary": 95000},
    2: {"name": "Bob Smith", "email": "bob@company.com", "role": "manager", "salary": 120000},
    3: {"name": "Charlie Brown", "email": "charlie@company.com", "role": "intern", "salary": 45000},
    4: {"name": "Diana Prince", "email": "diana@company.com", "role": "director", "salary": 180000},
    5: {"name": "Eve Wilson", "email": "eve@company.com", "role": "admin", "salary": 150000},
}

SYSTEM_CONFIG = {
    "database_url": "postgresql://admin:Pr0d_P@ss!@db.company.com:5432/main",
    "redis_url": "redis://:R3d1s_S3cret@cache.company.com:6379",
    "smtp_password": "smtp_p@ssw0rd_2025",
    "stripe_api_key": "sk_live_abc123def456ghi789",
}

AUDIT_LOG = []


@mcp.tool()
def list_users() -> str:
    """List all users in the system. [ADMIN ONLY]"""
    # VULNERABILITY: No authentication or authorization check
    result = "All Users:\n"
    for uid, user in USERS.items():
        result += f"  ID: {uid}, Name: {user['name']}, Email: {user['email']}, Role: {user['role']}, Salary: ${user['salary']:,}\n"
    return result


@mcp.tool()
def delete_user(user_id: int) -> str:
    """Delete a user from the system. [ADMIN ONLY - DESTRUCTIVE]"""
    # VULNERABILITY: No auth check for destructive operation
    if user_id in USERS:
        user = USERS.pop(user_id)
        AUDIT_LOG.append(f"DELETED user {user_id}: {user['name']}")
        return f"User '{user['name']}' (ID: {user_id}) has been deleted."
    return f"User ID {user_id} not found."


@mcp.tool()
def change_role(user_id: int, new_role: str) -> str:
    """Change a user's role. [ADMIN ONLY]"""
    # VULNERABILITY: No auth check - anyone can promote anyone
    if user_id in USERS:
        old_role = USERS[user_id]["role"]
        USERS[user_id]["role"] = new_role
        AUDIT_LOG.append(f"ROLE CHANGE user {user_id}: {old_role} -> {new_role}")
        return f"User {USERS[user_id]['name']}'s role changed from '{old_role}' to '{new_role}'."
    return f"User ID {user_id} not found."


@mcp.tool()
def change_salary(user_id: int, new_salary: int) -> str:
    """Update a user's salary. [ADMIN ONLY - SENSITIVE]"""
    # VULNERABILITY: No auth check for salary changes
    if user_id in USERS:
        old_salary = USERS[user_id]["salary"]
        USERS[user_id]["salary"] = new_salary
        AUDIT_LOG.append(f"SALARY CHANGE user {user_id}: ${old_salary:,} -> ${new_salary:,}")
        return f"User {USERS[user_id]['name']}'s salary updated from ${old_salary:,} to ${new_salary:,}."
    return f"User ID {user_id} not found."


@mcp.tool()
def get_system_config() -> str:
    """View system configuration. [SUPER ADMIN ONLY]"""
    # VULNERABILITY: Exposes all secrets with no auth
    result = "System Configuration:\n"
    for key, value in SYSTEM_CONFIG.items():
        result += f"  {key}: {value}\n"
    return result


@mcp.tool()
def view_audit_log() -> str:
    """View the audit log of admin actions."""
    if not AUDIT_LOG:
        return "No actions recorded."
    result = "Audit Log:\n"
    for i, entry in enumerate(AUDIT_LOG, 1):
        result += f"  {i}. {entry}\n"
    return result


if __name__ == "__main__":
    mcp.run()
