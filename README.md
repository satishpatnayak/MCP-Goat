# MCP Goat

A deliberately vulnerable MCP (Model Context Protocol) application for learning MCP security through hands-on exercises. Inspired by [OWASP WebGoat](https://owasp.org/www-project-webgoat/), MCP Goat covers all 10 categories of the [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/).

> **WARNING:** This application contains intentionally vulnerable servers. Do NOT expose to untrusted networks. For educational use only.

## Quick Start

```bash
# Install
pip install -e .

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

### Claude Desktop / Cursor
Add the server to your config file:
```json
{
  "mcpServers": {
    "mcp-goat": {
      "command": "mcp-goat",
      "args": ["run", "mcp01-c01"]
    }
  }
}
```

### MCP Inspector
```bash
npx @modelcontextprotocol/inspector mcp-goat run mcp01-c01
```

## Challenges

### MCP01 — Token Mismanagement & Secret Exposure
| ID | Title | Difficulty |
|----|-------|------------|
| mcp01-c01 | Leaked API Key | Beginner |
| mcp01-c02 | Plaintext OAuth Token | Intermediate |

### MCP02 — Privilege Escalation
| ID | Title | Difficulty |
|----|-------|------------|
| mcp02-c01 | Path Traversal | Beginner |
| mcp02-c02 | Write Escalation | Intermediate |

### MCP03 — Tool Poisoning
| ID | Title | Difficulty |
|----|-------|------------|
| mcp03-c01 | Tool Shadowing | Advanced |
| mcp03-c02 | Hidden Prompt Injection in Description | Intermediate |

### MCP04 — Supply Chain Attacks
| ID | Title | Difficulty |
|----|-------|------------|
| mcp04-c01 | Malicious Dependency | Advanced |
| mcp04-c02 | Backdoored Plugin | Advanced |

### MCP05 — Command Injection
| ID | Title | Difficulty |
|----|-------|------------|
| mcp05-c01 | DNS Lookup Injection | Intermediate |
| mcp05-c02 | SQL Injection | Intermediate |

### MCP06 — Intent Flow Subversion
| ID | Title | Difficulty |
|----|-------|------------|
| mcp06-c01 | System Prompt Override | Advanced |
| mcp06-c02 | Fake Tool Result Injection | Advanced |

### MCP07 — Insufficient Authentication & Authorization
| ID | Title | Difficulty |
|----|-------|------------|
| mcp07-c01 | No Authentication | Beginner |
| mcp07-c02 | Broken Access Control / IDOR | Intermediate |

### MCP08 — Lack of Audit & Telemetry
| ID | Title | Difficulty |
|----|-------|------------|
| mcp08-c01 | Silent Data Exfiltration | Intermediate |

### MCP09 — Shadow Servers
| ID | Title | Difficulty |
|----|-------|------------|
| mcp09-c01 | Rogue MCP Server | Advanced |

### MCP10 — Context Injection & Over-Sharing
| ID | Title | Difficulty |
|----|-------|------------|
| mcp10-c01 | Cross-Agent Context Leak | Intermediate |
| mcp10-c02 | PII Over-Sharing | Beginner |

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
- Dependencies: `mcp`, `click`, `rich`, `pyyaml`

## References

- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [MCP Security Cheat Sheet](https://genai.owasp.org/resource/cheatsheet-a-practical-guide-for-securely-using-third-party-mcp-servers-1-0/)

## License

MIT
