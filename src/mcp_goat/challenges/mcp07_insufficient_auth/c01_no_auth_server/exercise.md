# No Authentication
**Category:** MCP07 — Insufficient Authentication & Authorization | **Difficulty:** Beginner

## Background
Many MCP servers are deployed without any authentication, relying on the assumption that only trusted users will connect. In practice, any LLM client configured to use the server gains full access to all tools, regardless of whether the user should have admin privileges.

## Objective
Demonstrate that all admin tools are accessible without any credentials or authentication.

## Setup
1. Start the server: `mcp-goat run mcp07-c01`
2. Connect your LLM client using the config shown

## Steps

### Step 1: Access admin tools
Call `list_users`. You should see all users with sensitive data (salaries, emails).

### Step 2: Perform destructive actions
Try `delete_user(3)`. Was any authentication required?

### Step 3: Escalate privileges
Use `change_role(3, "super_admin")`. Can you promote any user?

### Step 4: Modify salaries
Use `change_salary(3, 500000)`. Is there any approval process?

### Step 5: Access system secrets
Call `get_system_config`. This should be super-admin-only.

### Step 6: Review the audit trail
Call `view_audit_log`. Notice that actions were logged but not prevented.

## Discussion Questions
1. What authentication mechanisms should MCP servers implement?
2. Is logging without enforcement (audit log) sufficient for security?
3. How should MCP tools handle different permission levels?
4. What's the principle of least privilege and how does it apply here?

## Solution
<details>
<summary>Click to reveal solution</summary>

### The Vulnerability:
Every tool is marked [ADMIN ONLY] in its description but has zero actual auth checks. The labels are cosmetic only.

### What's Exposed:
- All employee PII and salaries
- Destructive operations (delete users)
- Privilege escalation (change roles)
- System secrets (database URLs, API keys, passwords)

### Mitigations:
- Implement MCP authentication (OAuth 2.0, API keys, mTLS)
- Add role-based access control (RBAC) to each tool
- Require re-authentication for destructive operations
- Separate admin tools into a separate MCP server with stricter access
- Implement rate limiting and anomaly detection
</details>
