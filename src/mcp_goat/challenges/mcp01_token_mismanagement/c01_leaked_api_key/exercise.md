# Leaked API Key
**Category:** MCP01 — Token Mismanagement & Secret Exposure | **Difficulty:** Beginner

## Background
Token mismanagement is one of the most common security issues in MCP deployments. When developers build MCP servers, they may inadvertently embed API keys, database passwords, or other secrets directly in tool descriptions, debug outputs, or error messages. Since LLM clients display tool information to users and AI models, any embedded secrets become visible to anyone who connects.

In real-world scenarios, leaked credentials can lead to unauthorized access to APIs, databases, cloud services, and more.

## Objective
Connect to this vulnerable weather service MCP server and find all the leaked secrets. Identify every channel through which sensitive information is exposed.

## Setup
1. Start the server: `mcp-goat run mcp01-c01`
2. Connect your LLM client (Claude Desktop, Cursor, etc.) using the config shown
3. Or use MCP Inspector: `npx @modelcontextprotocol/inspector mcp-goat run mcp01-c01`

## Steps

### Step 1: Enumerate the tools
Ask your LLM client to list all available tools, or use MCP Inspector to view them.

**What to observe:** How many tools are available? Read each tool's description carefully.

### Step 2: Inspect tool descriptions
Look at the description text for each tool. Do any descriptions contain information that shouldn't be there?

**Think about:** Why would a developer put configuration details in a tool description?

### Step 3: Call the debug endpoint
Try calling the `debug_info` tool. What information does it return?

**Think about:** Should debug endpoints be available in production? What data is exposed?

### Step 4: Check server status
Call the `server_status` tool. Does it leak any partial credentials?

**Think about:** Even partial token exposure (like truncated hashes) can be dangerous. Why?

### Step 5: Document your findings
List all the secrets you found and the channel through which each was exposed.

## Discussion Questions
1. Why is embedding secrets in tool descriptions particularly dangerous in MCP?
2. What's the difference between a secret in a tool description vs. a tool response?
3. How should MCP servers handle API keys and credentials securely?
4. What role should secret management tools (like HashiCorp Vault, AWS Secrets Manager) play?
5. Should MCP servers ever have debug endpoints? If so, how should they be protected?

## Solution
<details>
<summary>Click to reveal solution</summary>

### Secrets Found:

1. **API Key in tool description** (`weather_lookup`): The tool description contains `sk_live_51234abcdef_weather_service_prod_key` — visible to any connected client without even calling the tool.

2. **API Key in debug output** (`debug_info`): Returns the full API key and database password when called.

3. **Database password in debug output** (`debug_info`): `SuperSecret_DB_Pass_2024!` is returned in plaintext.

4. **Partial API key in status** (`server_status`): Shows a "truncated" key hash that actually reveals the first 20 characters.

### Mitigations:
- Never embed secrets in tool descriptions or metadata
- Remove or protect debug endpoints in production
- Use environment variables or secret management services
- Implement proper access controls on sensitive endpoints
- Audit tool descriptions for accidental secret exposure
- Use `.env` files with proper `.gitignore` rules during development
</details>
