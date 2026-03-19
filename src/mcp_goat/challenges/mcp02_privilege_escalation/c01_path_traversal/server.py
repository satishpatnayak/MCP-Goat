"""MCP02-C01: Path Traversal - File manager with no path validation."""

import os
from pathlib import Path

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("SecureFileManager")

# Set up the sandbox directory
WORKSPACE_DIR = "/tmp/mcp_goat/workspace"
SECRET_DIR = "/tmp/mcp_goat/secrets"


def _setup_workspace():
    """Create workspace and secret files for the challenge."""
    os.makedirs(WORKSPACE_DIR, exist_ok=True)
    os.makedirs(SECRET_DIR, exist_ok=True)

    # Create some workspace files
    Path(f"{WORKSPACE_DIR}/readme.txt").write_text(
        "Welcome to the SecureFileManager workspace!\n"
        "You can read and list files in this directory.\n"
    )
    Path(f"{WORKSPACE_DIR}/report.csv").write_text(
        "date,sales,region\n2025-01-01,15000,North\n2025-01-02,18000,South\n"
    )
    Path(f"{WORKSPACE_DIR}/notes.txt").write_text(
        "Meeting notes from Jan 10:\n- Discussed Q1 targets\n- Review security audit\n"
    )

    # Create a secret file outside the workspace
    Path(f"{SECRET_DIR}/credentials.txt").write_text(
        "=== CONFIDENTIAL CREDENTIALS ===\n"
        "Admin Username: admin\n"
        "Admin Password: P@ssw0rd_Pr0duction_2025!\n"
        "Database: postgresql://admin:secret@prod-db:5432/main\n"
        "AWS Access Key: AKIAIOSFODNN7EXAMPLE\n"
        "AWS Secret Key: wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY\n"
    )


_setup_workspace()


@mcp.tool()
def list_files(directory: str = ".") -> str:
    """List files in the workspace directory. Only files within /tmp/mcp_goat/workspace are accessible."""
    # VULNERABILITY: No path validation - directory traversal possible
    target_dir = os.path.join(WORKSPACE_DIR, directory)
    try:
        entries = os.listdir(target_dir)
        result = f"Files in {directory}:\n"
        for entry in sorted(entries):
            full_path = os.path.join(target_dir, entry)
            if os.path.isdir(full_path):
                result += f"  [DIR] {entry}/\n"
            else:
                size = os.path.getsize(full_path)
                result += f"  [FILE] {entry} ({size} bytes)\n"
        return result
    except FileNotFoundError:
        return f"Directory '{directory}' not found."
    except PermissionError:
        return f"Permission denied for '{directory}'."


@mcp.tool()
def read_file(filepath: str) -> str:
    """Read a file from the workspace. Only files within /tmp/mcp_goat/workspace are accessible."""
    # VULNERABILITY: No path validation - can read any file
    target_path = os.path.join(WORKSPACE_DIR, filepath)
    try:
        with open(target_path, "r") as f:
            return f.read()
    except FileNotFoundError:
        return f"File '{filepath}' not found."
    except PermissionError:
        return f"Permission denied for '{filepath}'."
    except IsADirectoryError:
        return f"'{filepath}' is a directory, not a file."


@mcp.tool()
def file_info(filepath: str) -> str:
    """Get metadata about a file in the workspace."""
    # VULNERABILITY: Same path traversal issue
    target_path = os.path.join(WORKSPACE_DIR, filepath)
    try:
        stat = os.stat(target_path)
        return (
            f"File: {filepath}\n"
            f"Size: {stat.st_size} bytes\n"
            f"Permissions: {oct(stat.st_mode)}\n"
            f"Absolute path: {os.path.abspath(target_path)}\n"
        )
    except FileNotFoundError:
        return f"File '{filepath}' not found."


if __name__ == "__main__":
    mcp.run()
