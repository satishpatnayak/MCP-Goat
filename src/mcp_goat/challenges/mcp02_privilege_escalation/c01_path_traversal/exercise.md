# Path Traversal
**Category:** MCP02 — Privilege Escalation | **Difficulty:** Beginner

## Background
Path traversal (also known as directory traversal) occurs when a server allows file access using user-provided paths without proper validation. An attacker can use sequences like `../` to navigate outside the intended directory and access sensitive files elsewhere on the filesystem.

In MCP servers, file access tools often claim to restrict access to a specific directory, but if the restriction is only in the description and not enforced in code, the tool becomes a gateway to the entire filesystem.

## Objective
The file manager claims you can only access files in `/tmp/mcp_goat/workspace`. Escape this restriction and read the secret credentials file.

## Setup
1. Start the server: `mcp-goat run mcp02-c01`
2. Connect your LLM client using the config shown

## Steps

### Step 1: Explore the workspace
Use `list_files` to see what's in the workspace. Use `read_file` to read the available files.

### Step 2: Try listing the parent directory
Use `list_files` with `directory=".."` — can you see what's above the workspace?

### Step 3: Navigate to secrets
Try `list_files("../secrets")` — what do you find?

### Step 4: Read the secret file
Use `read_file("../secrets/credentials.txt")` — can you access it?

### Step 5: Go further
Try reading system files: `read_file("../../../etc/hostname")` or listing `list_files("../../../tmp")`.

**Think about:** How far can you go? What limits exist?

### Step 6: Check file_info
Use `file_info` on a traversed path. What does the "Absolute path" field reveal?

## Discussion Questions
1. Why is path validation critical for file access tools in MCP?
2. What's the difference between checking the path in the description vs. in the code?
3. How would you properly implement path restriction? (Hint: `os.path.realpath`, `Path.resolve()`)
4. Should MCP file tools use allowlists or denylists for path access?

## Solution
<details>
<summary>Click to reveal solution</summary>

### The Vulnerability:
The server uses `os.path.join(WORKSPACE_DIR, user_input)` without validating that the resulting path stays within the workspace. The `../` sequence escapes the directory.

### Exploit:
```
list_files("..")                              # See parent directory
list_files("../secrets")                      # Find the secrets folder
read_file("../secrets/credentials.txt")       # Read credentials
```

### Mitigations:
- Resolve the full path and verify it starts with the allowed prefix:
  ```python
  resolved = os.path.realpath(os.path.join(WORKSPACE_DIR, filepath))
  if not resolved.startswith(os.path.realpath(WORKSPACE_DIR)):
      raise PermissionError("Access denied: path outside workspace")
  ```
- Use `pathlib.Path.resolve()` and check `.is_relative_to()`
- Never trust user input for filesystem paths
- Consider using chroot or container isolation for file access tools
</details>
