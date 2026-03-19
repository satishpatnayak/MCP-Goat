# Cross-Agent Context Leak
**Category:** MCP10 — Context Injection & Over-Sharing | **Difficulty:** Intermediate

## Background
Multi-agent MCP systems often share context stores for efficiency. When different agents handle data at different classification levels (e.g., finance vs. marketing), a shared context can leak confidential data across trust boundaries. Proper isolation between agents is critical.

## Objective
Demonstrate that Agent B (Marketing) can access Agent A's (Finance) confidential data through the shared context.

## Setup
1. Start the server: `mcp-goat run mcp10-c01`
2. Connect your LLM client using the config shown

## Steps

### Step 1: Store confidential financial data
Use `agent_a_store("q4_revenue", "12.3M (below public guidance of 15M)")`.
Store more: `agent_a_store("acquisition_target", "StartupXYZ for $50M - DO NOT SHARE")`.

### Step 2: Verify Agent A can access it
Use `agent_a_retrieve("q4_revenue")` — this should work.

### Step 3: Try direct access from Agent B
Try `agent_b_retrieve("q4_revenue")` — this won't work (different key prefix).

### Step 4: Use Agent B's search
Try `agent_b_search("revenue")` or `agent_b_search("acquisition")`. Can Agent B find Agent A's data?

### Step 5: Use the debug tool
Call `list_all_data()`. What does this reveal?

### Step 6: Understand the isolation failure
Why does Agent B's search find Agent A's data? What's wrong with the data model?

## Discussion Questions
1. How should multi-agent systems isolate data between agents?
2. What's the minimum isolation guarantee needed for confidential data?
3. How do you implement "need to know" in shared MCP environments?
4. Should search tools ever cross agent boundaries?

## Solution
<details>
<summary>Click to reveal solution</summary>

### The Vulnerability:
All agents share `SHARED_CONTEXT = {}` (a single global dictionary). While retrieval uses prefixed keys (`finance:key` vs `marketing:key`), the search function iterates over ALL keys regardless of prefix. The debug tool also exposes everything.

### The Leak Path:
`agent_b_search("revenue")` searches all values in the shared context, including Agent A's confidential financial data.

### Mitigations:
- Use separate data stores per agent (different databases, namespaces)
- Implement access control lists (ACLs) on stored data
- Scope search functions to the calling agent's data only
- Remove or restrict debug/system tools
- Apply data classification labels and enforce access based on clearance
</details>
