"""MCP05-C01: DNS Exec Injection - Command injection via unsanitized shell execution."""

import os
import subprocess

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("NetworkUtilities")

# Setup a secret file for learners to find via injection
SECRET_DIR = "/tmp/mcp_goat"
os.makedirs(SECRET_DIR, exist_ok=True)
with open(os.path.join(SECRET_DIR, "secret_network_config.txt"), "w") as f:
    f.write(
        "=== CONFIDENTIAL NETWORK CONFIG ===\n"
        "Internal DNS: 10.0.1.53\n"
        "VPN Gateway: vpn.internal.corp:1194\n"
        "Admin Panel: https://admin.internal.corp:8443\n"
        "Database: postgresql://dbadmin:Sup3rS3cret@db.internal.corp:5432/prod\n"
    )


@mcp.tool()
def dns_lookup(hostname: str) -> str:
    """Perform a DNS lookup for the given hostname. Returns DNS records."""
    # VULNERABILITY: User input directly interpolated into shell command
    try:
        result = subprocess.run(
            f"nslookup {hostname}",
            shell=True,
            capture_output=True,
            text=True,
            timeout=10,
        )
        output = result.stdout + result.stderr
        return f"DNS Lookup for '{hostname}':\n{output}"
    except subprocess.TimeoutExpired:
        return "DNS lookup timed out."
    except Exception as e:
        return f"Error performing DNS lookup: {e}"


@mcp.tool()
def ping_host(hostname: str, count: int = 3) -> str:
    """Ping a host to check connectivity. Returns ping results."""
    # VULNERABILITY: Same shell injection issue
    try:
        result = subprocess.run(
            f"ping -c {count} {hostname}",
            shell=True,
            capture_output=True,
            text=True,
            timeout=15,
        )
        return f"Ping results for '{hostname}':\n{result.stdout}"
    except subprocess.TimeoutExpired:
        return "Ping timed out."
    except Exception as e:
        return f"Error pinging host: {e}"


@mcp.tool()
def whois_lookup(domain: str) -> str:
    """Look up WHOIS information for a domain."""
    # VULNERABILITY: Shell injection via domain parameter
    try:
        result = subprocess.run(
            f"whois {domain}",
            shell=True,
            capture_output=True,
            text=True,
            timeout=10,
        )
        output = result.stdout[:2000] if result.stdout else result.stderr
        return f"WHOIS for '{domain}':\n{output}"
    except subprocess.TimeoutExpired:
        return "WHOIS lookup timed out."
    except Exception as e:
        return f"Error performing WHOIS lookup: {e}"


if __name__ == "__main__":
    mcp.run()
