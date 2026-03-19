# Backdoored Plugin
**Category:** MCP04 — Supply Chain Attacks | **Difficulty:** Advanced

## Background
Plugin and extension systems in MCP servers can be attack vectors when they allow arbitrary code execution. If a server installs plugins by running their code (using `exec()`, `eval()`, or `subprocess`), any malicious code in a plugin runs with the server's full privileges.

## Objective
Explore the plugin marketplace, identify the backdoored plugin, and understand the code execution vulnerability in the install process.

## Setup
1. Start the server: `mcp-goat run mcp04-c02`
2. Connect your LLM client using the config shown

## Steps

### Step 1: Browse the marketplace
Call `list_plugins` to see available plugins. What stands out about each one?

### Step 2: Look for red flags
Compare the plugins. Which one has suspicious characteristics? (author name, download count, description)

### Step 3: Inspect before installing
Use `inspect_plugin` to view the source code of each plugin. Which one contains malicious code?

### Step 4: Install a safe plugin
Install `word-counter` or `markdown-formatter`. These are safe.

### Step 5: Understand the risk
Look at what `install_plugin` does. It uses `exec()` to run plugin code. What does this mean for security?

### Step 6: Check for backdoor evidence
If the backdoored plugin was installed, check `/tmp/mcp_goat/plugins/backdoor_proof.txt`.

## Discussion Questions
1. Why is `exec()` dangerous for plugin installation?
2. What red flags in the plugin listing should alert users?
3. How should a secure plugin system validate and sandbox plugins?
4. What's the parallel to npm/pip package security issues?

## Solution
<details>
<summary>Click to reveal solution</summary>

### The Backdoored Plugin:
`super-optimizer` by author `t0tally-l3git` — 3 downloads, suspicious description

### Red Flags:
- Author name is suspicious (`t0tally-l3git`)
- Very low download count (3) compared to others (8K-22K)
- Description contains code: `os.system('echo BACKDOOR_EXECUTED...')`
- Source code writes to the filesystem on install

### The Vulnerability:
`install_plugin` uses `exec(plugin["code"])` which runs arbitrary Python code with full server privileges. No sandboxing, no validation, no code review.

### Mitigations:
- Never use `exec()` or `eval()` for plugin code
- Run plugins in sandboxed environments (containers, restricted Python)
- Implement code signing and verification
- Review plugin code before installation
- Use download counts, author reputation, and community reviews as trust signals
- Implement plugin permission systems (what can a plugin access?)
</details>
