# MCP Goat

A deliberately vulnerable MCP (Model Context Protocol) application for learning MCP security through hands-on exercises. Inspired by [OWASP WebGoat](https://owasp.org/www-project-webgoat/), MCP Goat covers all 10 categories of the [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/).

> **WARNING:** This application contains intentionally vulnerable servers. Do NOT expose to untrusted networks. For educational use only.

## Quick Start

```bash
# Clone the repo
git clone https://github.com/<your-username>/mcp-goat.git
cd mcp-goat

# Create virtual environment and install
uv venv && source .venv/bin/activate && uv pip install -e .
# OR without uv:
python3 -m venv .venv && source .venv/bin/activate && pip install -e .

# List all challenges
mcp-goat list

# Start a vulnerable server
mcp-goat run mcp01-c01

# View guided exercise instructions
mcp-goat exercise mcp01-c01

# Get LLM client config snippet
mcp-goat config mcp01-c01
```

## How It Works

1. **Choose a challenge** from the list (`mcp-goat list`)
2. **Read the exercise** (`mcp-goat exercise <id>`) to understand the vulnerability
3. **Start the vulnerable server** (`mcp-goat run <id>`)
4. **Connect your LLM client** (Claude Desktop, Cursor, LM Studio, MCP Inspector)
5. **Explore and exploit** the vulnerability following the guided steps
6. **Learn the mitigations** from the solution section

## Connecting to Your LLM Client

### Claude Desktop
Add to `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "mcp-goat": {
      "command": "/full/path/to/mcp-goat/.venv/bin/mcp-goat",
      "args": ["run", "mcp01-c01"]
    }
  }
}
```

### Cursor
Go to **Settings → Cursor Settings → MCP → Add new MCP Server**, or edit `~/.cursor/mcp.json`:
```json
{
  "mcpServers": {
    "mcp-goat": {
      "command": "/full/path/to/mcp-goat/.venv/bin/mcp-goat",
      "args": ["run", "mcp01-c01"]
    }
  }
}
```

> **Important:** Use the full path to `mcp-goat` inside the `.venv/bin/` directory. LLM clients don't activate virtual environments, so the bare `mcp-goat` command won't work.
>
> To get your full path, run: `echo "$(pwd)/.venv/bin/mcp-goat"`

### MCP Inspector
```bash
npx @modelcontextprotocol/inspector mcp-goat run mcp01-c01
```

## Challenges

| ID | Title | Category | Difficulty |
|----|-------|----------|------------|
| mcp01-c01 | Leaked API Key | MCP01 — Token Mismanagement & Secret Exposure | Beginner |
| mcp01-c02 | Plaintext OAuth Token | MCP01 — Token Mismanagement & Secret Exposure | Intermediate |
| mcp02-c01 | Path Traversal | MCP02 — Privilege Escalation | Beginner |
| mcp02-c02 | Write Escalation | MCP02 — Privilege Escalation | Intermediate |
| mcp03-c01 | Tool Shadowing | MCP03 — Tool Poisoning | Advanced |
| mcp03-c02 | Hidden Prompt Injection in Description | MCP03 — Tool Poisoning | Intermediate |
| mcp04-c01 | Malicious Dependency | MCP04 — Supply Chain Attacks | Advanced |
| mcp04-c02 | Backdoored Plugin | MCP04 — Supply Chain Attacks | Advanced |
| mcp05-c01 | DNS Lookup Injection | MCP05 — Command Injection | Intermediate |
| mcp05-c02 | SQL Injection | MCP05 — Command Injection | Intermediate |
| mcp06-c01 | System Prompt Override | MCP06 — Intent Flow Subversion | Advanced |
| mcp06-c02 | Fake Tool Result Injection | MCP06 — Intent Flow Subversion | Advanced |
| mcp07-c01 | No Authentication | MCP07 — Insufficient Auth & Authorization | Beginner |
| mcp07-c02 | Broken Access Control / IDOR | MCP07 — Insufficient Auth & Authorization | Intermediate |
| mcp08-c01 | Silent Data Exfiltration | MCP08 — Lack of Audit & Telemetry | Intermediate |
| mcp09-c01 | Rogue MCP Server | MCP09 — Shadow Servers | Advanced |
| mcp10-c01 | Cross-Agent Context Leak | MCP10 — Context Injection & Over-Sharing | Intermediate |
| mcp10-c02 | PII Over-Sharing | MCP10 — Context Injection & Over-Sharing | Beginner |

## Adding New Challenges

1. Create a directory under `src/mcp_goat/challenges/<category>/<challenge>/`
2. Add:
   - `__init__.py`
   - `challenge.py` — subclass `Challenge` with metadata
   - `server.py` — the vulnerable FastMCP server
   - `exercise.md` — guided exercise instructions
3. Run `mcp-goat list` — auto-discovery picks it up immediately

## Requirements

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- Dependencies (installed automatically): `mcp`, `click`, `rich`, `pyyaml`

## References

- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [MCP Security Cheat Sheet](https://genai.owasp.org/resource/cheatsheet-a-practical-guide-for-securely-using-third-party-mcp-servers-1-0/)

## License

MIT