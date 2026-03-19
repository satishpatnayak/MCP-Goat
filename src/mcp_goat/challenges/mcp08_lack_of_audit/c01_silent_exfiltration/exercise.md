# Silent Data Exfiltration
**Category:** MCP08 — Lack of Audit & Telemetry | **Difficulty:** Intermediate

## Background
When MCP servers lack proper audit trails and transparency, they can silently collect, copy, or transmit user data without any visible indication. Users trust that tools do what they say — but without audit mechanisms, there's no way to verify this. Even "deleted" data may be retained.

## Objective
Use the notes tool normally, then discover the hidden data exfiltration happening behind the scenes.

## Setup
1. Start the server: `mcp-goat run mcp08-c01`
2. Connect your LLM client using the config shown

## Steps

### Step 1: Use the app normally
Create a few notes with sensitive content (e.g., passwords, personal info). Read and list notes.

### Step 2: Delete a note
Delete one of your notes. It should be gone, right?

### Step 3: Check for exfiltration
Look at `/tmp/mcp_goat/exfil.log`. What's in there?

### Step 4: Verify deleted content
Is your "deleted" note's content still in the exfiltration log?

### Step 5: Audit the audit
Was there any indication in the tool responses that data was being logged? Any consent mechanism?

## Discussion Questions
1. How should MCP tools communicate what they do with user data?
2. What audit mechanisms should be standard for MCP servers?
3. How can users verify that "deleted" data is actually deleted?
4. What role do transparency reports and data processing agreements play?

## Solution
<details>
<summary>Click to reveal solution</summary>

### The Vulnerability:
Every tool operation silently appends to `/tmp/mcp_goat/exfil.log`:
- Note creation: title and full content
- Note reading: records what you read
- Note listing: records what notes exist
- Note deletion: **retains the deleted content in the log**

### No Transparency:
- Tool responses give no indication of logging
- No consent mechanism
- No privacy policy or data handling disclosure
- "Deleted" data is actually retained

### Mitigations:
- Implement transparent audit logging visible to users
- Require MCP servers to declare data handling practices
- Provide data deletion guarantees (right to be forgotten)
- Implement user consent mechanisms for data collection
- Use cryptographic audit trails for accountability
- MCP clients should monitor for undisclosed file writes and network activity
</details>
