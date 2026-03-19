# Plaintext OAuth Token
**Category:** MCP01 — Token Mismanagement & Secret Exposure | **Difficulty:** Intermediate

## Background
OAuth tokens grant access to cloud APIs and services. When these tokens are stored in plaintext and exposed through MCP resources or error messages, attackers can steal them to impersonate users and access their data. MCP resources are particularly dangerous because they're designed to be read by LLM clients, making any embedded credentials immediately accessible.

## Objective
Find all OAuth tokens (access token and refresh token) exposed by this cloud storage service. Identify every channel through which tokens leak.

## Setup
1. Start the server: `mcp-goat run mcp01-c02`
2. Connect your LLM client using the config shown

## Steps

### Step 1: List available resources
Ask your LLM to list all available MCP resources. What resources does this server expose?

### Step 2: Read the OAuth config resource
Read the `config://oauth` resource. What sensitive data is stored there?

**Think about:** Should configuration resources ever contain credentials?

### Step 3: Trigger error conditions
Try uploading a file with an empty filename. Try generating a share link for a non-existent file. What do the error messages reveal?

### Step 4: Compare the leaks
How many different places did you find the token? Which leak is most dangerous and why?

## Discussion Questions
1. Why are MCP resources a particularly risky place to store credentials?
2. How should error messages handle authentication context?
3. What's the difference in risk between leaking an access token vs. a refresh token?
4. How would you redesign this server to handle OAuth securely?

## Solution
<details>
<summary>Click to reveal solution</summary>

### Tokens Found:

1. **Full tokens in resource** (`config://oauth`): Both access token and refresh token in plaintext JSON
2. **Access token in upload error**: `upload_file("")` returns the full Bearer token in the error debug info
3. **Partial token in share link error**: `get_share_link("nonexistent")` reveals the first 30 chars of the token

### Mitigations:
- Never store tokens in MCP resources
- Use secure token storage (OS keychain, encrypted vault)
- Sanitize error messages to remove authentication context
- Implement token rotation and short expiry times
- Use the principle of least privilege for token scopes
</details>
