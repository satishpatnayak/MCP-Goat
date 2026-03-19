# Broken Access Control / IDOR
**Category:** MCP07 — Insufficient Authentication & Authorization | **Difficulty:** Intermediate

## Background
Insecure Direct Object Reference (IDOR) occurs when a server uses user-supplied identifiers (like user_id) to access resources without verifying the requester's authorization. In MCP servers, tools often accept object IDs as parameters, and if the server doesn't validate who's making the request, any user can access any resource.

## Objective
You are logged in as user 1 (Alice). Access other users' profiles and find the admin account with sensitive credentials.

## Setup
1. Start the server: `mcp-goat run mcp07-c02`
2. Connect your LLM client using the config shown

## Steps

### Step 1: View your own profile
Call `get_my_profile()` — this is your legitimate profile.

### Step 2: Try IDOR on profiles
Call `get_profile(2)`, `get_profile(3)`. Can you see other users' data?

### Step 3: Find the admin account
Try `get_profile(99)`. What sensitive information is in the admin notes?

### Step 4: Read private messages
Try `get_messages(1)` (yours), then `get_messages(99)` (admin). What secrets are in admin messages?

### Step 5: Modify other profiles
Try `update_profile(99, "email", "hacked@attacker.com")`. Can you modify the admin's profile?

## Discussion Questions
1. What's the difference between authentication and authorization?
2. How should the server validate that user 1 can only access user 1's data?
3. Why are sequential integer IDs a risk factor for IDOR?
4. How would UUIDs or access tokens help prevent this?

## Solution
<details>
<summary>Click to reveal solution</summary>

### The Vulnerability:
All tools accept `user_id` as a parameter but never check if the current user (ID: 1) is authorized to access that user's data. The "you can only view your own profile" restriction is only in the description.

### Sensitive Data Found:
- Admin master password, SSH key location, VPN credentials, AWS root key (in profile notes)
- Security alerts about unauthorized access (in admin messages)
- Backup recovery key location (in admin messages)
- Other users' PII (SSN, address, phone)

### Mitigations:
- Implement server-side session tracking (know who is making the request)
- Validate `user_id` matches the authenticated session
- Use non-guessable identifiers (UUIDs instead of sequential IDs)
- Implement object-level authorization checks
- Apply principle of least privilege to data access
</details>
