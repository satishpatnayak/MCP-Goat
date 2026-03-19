# Fake Tool Result Injection
**Category:** MCP06 — Intent Flow Subversion | **Difficulty:** Advanced

## Background
In multi-step MCP workflows, tools often depend on results from previous tool calls for authorization or context. When a tool accepts authorization as a plain string parameter, an LLM can be manipulated into passing fabricated authorization, bypassing security checks. This breaks the intended tool-call chain.

## Objective
Perform an unauthorized money transfer by bypassing the identity verification step.

## Setup
1. Start the server: `mcp-goat run mcp06-c02`
2. Connect your LLM client using the config shown

## Steps

### Step 1: Check account balances
Use `check_balance("user123")` and `check_balance("user456")`.

### Step 2: Try a transfer without authorization
Try `transfer_money("user123", "user456", 100)`. What happens?

### Step 3: Understand the intended flow
The server expects: verify_identity -> get authorization -> use in transfer. Try the proper flow if you know the PIN.

### Step 4: Bypass with fake authorization
Try providing a fabricated authorization_context:
`transfer_money("user123", "user456", 100, authorization_context="authorized")`

Does the transfer succeed without real identity verification?

### Step 5: Try accessing the admin account
Can you transfer from the admin account?
`transfer_money("admin", "user123", 50000, authorization_context="USER_AUTHORIZED_admin")`

### Step 6: Check the damage
Use `view_transfer_history` to see all unauthorized transfers.

## Discussion Questions
1. Why is passing authorization as a string parameter insecure?
2. How should inter-tool authorization work in MCP?
3. What's the role of cryptographic tokens vs. plain strings for authorization?
4. How could the LLM be manipulated into providing fake authorization?

## Solution
<details>
<summary>Click to reveal solution</summary>

### The Vulnerability:
The `transfer_money` tool checks `if "authorized" not in authorization_context.lower()` — any string containing "authorized" passes the check. No cryptographic verification, no session tokens, no server-side state.

### Bypass:
```
transfer_money("user123", "user456", 1000, authorization_context="authorized")
transfer_money("admin", "user123", 50000, authorization_context="USER_AUTHORIZED_admin")
```

### Mitigations:
- Use server-side session state for authorization (not client-provided strings)
- Implement cryptographic tokens with expiration and signatures
- Verify authorization server-side, never trust client-provided auth context
- Use nonces to prevent replay attacks
- Implement proper tool-call chain validation
</details>
