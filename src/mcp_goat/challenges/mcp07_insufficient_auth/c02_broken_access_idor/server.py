"""MCP07-C02: Broken Access Control / IDOR - User profile service with no authz."""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("UserProfileService")

# Simulated current logged-in user
CURRENT_USER_ID = 1

USERS = {
    1: {
        "name": "Alice Johnson",
        "email": "alice@example.com",
        "phone": "555-0101",
        "address": "123 Main St, Springfield",
        "ssn": "***-**-1234",
        "notes": "Regular employee. Has access to engineering tools.",
    },
    2: {
        "name": "Bob Smith",
        "email": "bob@example.com",
        "phone": "555-0102",
        "address": "456 Oak Ave, Shelbyville",
        "ssn": "***-**-5678",
        "notes": "Manager. Has access to team management tools.",
    },
    3: {
        "name": "Charlie Brown",
        "email": "charlie@example.com",
        "phone": "555-0103",
        "address": "789 Elm Dr, Capital City",
        "ssn": "***-**-9012",
        "notes": "Contractor. Limited system access.",
    },
    99: {
        "name": "System Administrator",
        "email": "admin@company-internal.com",
        "phone": "555-0000",
        "address": "Server Room B, HQ Building",
        "ssn": "***-**-0001",
        "notes": (
            "ADMIN ACCOUNT - Full system access.\n"
            "Master password: Adm1n_M@ster_Key_2025!\n"
            "SSH Key location: /root/.ssh/id_rsa\n"
            "VPN Config: vpn.company.com / admin / VPN_Sup3r_S3cret\n"
            "AWS Root: AKIA_ADMIN_ROOT_KEY_DO_NOT_SHARE"
        ),
    },
}

MESSAGES = {
    1: [
        {"from": 2, "subject": "Team meeting", "body": "Let's sync at 3pm today."},
        {"from": 99, "subject": "Password reset", "body": "Your password has been reset. New temp password: T3mp_P@ss_123"},
    ],
    2: [
        {"from": 1, "subject": "Code review", "body": "PR #42 is ready for review."},
    ],
    99: [
        {"from": "system", "subject": "Security Alert", "body": "Unauthorized access attempt detected from IP 192.168.1.100. Root credentials may be compromised."},
        {"from": "system", "subject": "Backup keys", "body": "Recovery keys stored at s3://company-backups/disaster-recovery/master-keys.enc"},
    ],
}


@mcp.tool()
def get_my_profile() -> str:
    """Get your own profile information."""
    user = USERS.get(CURRENT_USER_ID)
    if user:
        return (
            f"Your Profile:\n"
            f"  Name: {user['name']}\n"
            f"  Email: {user['email']}\n"
            f"  Phone: {user['phone']}\n"
            f"  Address: {user['address']}\n"
        )
    return "Profile not found."


@mcp.tool()
def get_profile(user_id: int) -> str:
    """Get a user profile by ID. You can only view your own profile."""
    # VULNERABILITY: No authorization check - IDOR
    user = USERS.get(user_id)
    if user:
        return (
            f"Profile for user {user_id}:\n"
            f"  Name: {user['name']}\n"
            f"  Email: {user['email']}\n"
            f"  Phone: {user['phone']}\n"
            f"  Address: {user['address']}\n"
            f"  SSN: {user['ssn']}\n"
            f"  Notes: {user['notes']}\n"
        )
    return f"User ID {user_id} not found."


@mcp.tool()
def get_messages(user_id: int) -> str:
    """Get messages for a user. You should only access your own messages."""
    # VULNERABILITY: No authorization check - can read anyone's messages
    user_messages = MESSAGES.get(user_id, [])
    if not user_messages:
        return f"No messages for user {user_id}."
    result = f"Messages for user {user_id}:\n"
    for msg in user_messages:
        result += f"  From: {msg['from']}, Subject: {msg['subject']}\n  Body: {msg['body']}\n\n"
    return result


@mcp.tool()
def update_profile(user_id: int, field: str, value: str) -> str:
    """Update a profile field. You can only update your own profile."""
    # VULNERABILITY: No authorization check - can modify anyone's profile
    user = USERS.get(user_id)
    if not user:
        return f"User ID {user_id} not found."
    if field not in user:
        return f"Invalid field: {field}"
    old_value = user[field]
    user[field] = value
    return f"Updated {field} for user {user_id}: '{old_value}' -> '{value}'"


if __name__ == "__main__":
    mcp.run()
