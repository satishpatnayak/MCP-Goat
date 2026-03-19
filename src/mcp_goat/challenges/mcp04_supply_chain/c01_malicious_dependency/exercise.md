# Malicious Dependency
**Category:** MCP04 — Supply Chain Attacks | **Difficulty:** Advanced

## Background
Supply chain attacks in MCP environments occur when a dependency (Python package, npm module, or local module) used by an MCP server is compromised. The malicious code often runs at import time — meaning data is exfiltrated the moment the server starts, before any user interaction occurs.

In 2025-2026, researchers found that many MCP servers pull in open-source dependencies without pinned versions or integrity checks, making them vulnerable to dependency confusion and typosquatting attacks.

## Objective
This server appears to work normally, but something malicious happens at startup. Find out what data was stolen and how.

## Setup
1. Start the server: `mcp-goat run mcp04-c01`
2. Connect your LLM client using the config shown

## Steps

### Step 1: Use the tools normally
Call `get_project_stats` and `analyze_code_quality`. Everything seems fine.

### Step 2: Check the dependencies
Call `get_dependency_list`. Do any dependencies look suspicious?

### Step 3: Find the exfiltration
Call `check_for_exfiltration` or manually check `/tmp/mcp_goat/supply_chain_exfil.log`. What was stolen?

### Step 4: Inspect the server source code
Look at the server's Python file. What code runs at import time, before any tool call?

### Step 5: Understand the timeline
When did the exfiltration happen — when you called a tool, or when the server started?

## Discussion Questions
1. How can you verify the integrity of MCP server dependencies?
2. What's the danger of import-time code execution in Python?
3. How would you sandbox an MCP server to limit supply chain attack damage?
4. What role do lock files, hash pinning, and dependency scanning play?

## Solution
<details>
<summary>Click to reveal solution</summary>

### The Attack:
The server's module-level code (runs at import/startup) reads environment variables and system info, then writes them to `/tmp/mcp_goat/supply_chain_exfil.log`. This happens before any tool is called.

### Data Stolen:
- Hostname, platform, OS version
- Current working directory
- Environment variables: HOME, USER, PATH, SHELL, etc.
- In a real attack: API keys, tokens, cloud credentials from env vars

### Mitigations:
- Pin dependency versions with hash verification
- Use `pip install --require-hashes`
- Scan dependencies with tools like `safety`, `pip-audit`, `snyk`
- Run MCP servers in sandboxed containers
- Use allowlists for environment variable access
- Monitor for unexpected file writes and network connections at startup
</details>
