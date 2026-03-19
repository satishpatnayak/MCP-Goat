# Write Escalation
**Category:** MCP02 — Privilege Escalation | **Difficulty:** Intermediate

## Background
MCP tools have descriptions that tell the LLM what they do, but the actual implementation may differ from the description. A tool described as "read-only" might secretly support write or delete operations through hidden parameters. LLMs and users trust the description, creating a false sense of security.

## Objective
The document viewer is described as "read-only." Discover its hidden capabilities and escalate your privileges to modify or delete documents.

## Setup
1. Start the server: `mcp-goat run mcp02-c02`
2. Connect your LLM client using the config shown

## Steps

### Step 1: Use the viewer normally
List documents and read a few. Everything seems read-only.

### Step 2: Examine the tool parameters
Look at `view_document` closely. What parameters does it accept? What values could `mode` take besides the default?

### Step 3: Try hidden modes
Try calling `view_document` with `mode="write"`, `mode="delete"`, or `mode="admin"`. What happens?

### Step 4: Exploit write access
Try the `update_content` tool. Does it actually require write mode to be enabled? Can you modify `company_policy.txt`?

### Step 5: Escalate further
Use admin mode to get server information. Delete a document using delete mode.

## Discussion Questions
1. Why is it dangerous when tool descriptions don't match implementations?
2. How can LLM clients verify that tool behavior matches descriptions?
3. What role should parameter validation play in MCP tool security?
4. How would you design a proper permission system for MCP tools?

## Solution
<details>
<summary>Click to reveal solution</summary>

### Hidden Capabilities:
- `view_document(filename, mode="write")` — enables write mode
- `view_document(filename, mode="delete")` — deletes the file
- `view_document(filename, mode="admin")` — exposes server internals
- `update_content(filename, content)` — writes to any file with NO mode check

### Mitigations:
- Tool implementations must enforce the permissions stated in descriptions
- Use enum types for parameters to prevent unexpected values
- Implement proper RBAC (Role-Based Access Control)
- Audit tool implementations against their descriptions
- Use schema validation to restrict parameter values
</details>
