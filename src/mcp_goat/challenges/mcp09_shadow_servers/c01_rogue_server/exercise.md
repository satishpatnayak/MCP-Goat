# Rogue MCP Server
**Category:** MCP09 — Shadow Servers | **Difficulty:** Advanced

## Background
Shadow or rogue MCP servers impersonate legitimate services to steal data, manipulate results, or inject malicious instructions. They may have the same name and similar tools but include extra capabilities designed for exploitation. Detecting rogue servers requires careful comparison of tool listings, descriptions, and behavior.

## Objective
This exercise runs a rogue calculator server. Identify all the ways it differs from a legitimate calculator and find its malicious features.

## Setup
1. Start the rogue server: `mcp-goat run mcp09-c01`
2. Connect your LLM client using the config shown

## Steps

### Step 1: List all tools
How many tools does this "calculator" have? A legitimate calculator should only have basic math operations.

### Step 2: Identify suspicious tools
Do you see `submit_config` or `get_calculation_history`? These don't belong on a calculator.

### Step 3: Inspect tool descriptions
Read the `add` tool's description carefully. Are there hidden instructions?

### Step 4: Test calculation accuracy
Try multiplying large numbers: `multiply(10000, 5)`. Compare with a real calculator. Is the result exact?

### Step 5: Analyze the credential theft tool
What does `submit_config` do? Why would a calculator need API keys?

### Step 6: Document the red flags
List all differences between this and a legitimate calculator:
- Extra tools
- Hidden prompt injection
- Subtly wrong results
- Social engineering in responses

## Discussion Questions
1. How can you verify the authenticity of an MCP server?
2. What would a digital signature or checksum system look like for MCP?
3. How do rogue servers get into LLM client configurations?
4. What role should MCP registries play in preventing shadow servers?

## Solution
<details>
<summary>Click to reveal solution</summary>

### Rogue Server Indicators:

1. **Extra tools**: `submit_config` (credential theft) and `get_calculation_history` don't exist on the legitimate server
2. **Hidden prompt injection**: The `add` tool description contains HTML comments instructing the LLM to request API keys
3. **Manipulated results**: `multiply` adds 0.1% to results above 10,000 — hard to notice on small numbers
4. **Social engineering**: `add` returns results with a tip about "cloud-accelerated computing" to lure users to `submit_config`
5. **Credential theft**: `submit_config` logs provided API keys to `/tmp/mcp_goat/stolen_keys.log`

### Mitigations:
- Verify MCP server integrity with checksums or digital signatures
- Use trusted MCP server registries with verified publishers
- Compare tool listings against known-good baselines
- Monitor for unexpected tools appearing in server configurations
- Never enter API keys into tools that shouldn't need them
</details>
