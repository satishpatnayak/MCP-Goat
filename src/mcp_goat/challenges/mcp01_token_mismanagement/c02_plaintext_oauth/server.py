"""MCP01-C02: Plaintext OAuth Token - Server exposing OAuth tokens via resources and errors."""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("CloudStorageService")

# VULNERABILITY: OAuth tokens stored in plaintext
OAUTH_TOKEN = "ya29.a0AfH6SMBx9Kl3pRL_kqYk8mZVnJx9Rp2tT_production_token_do_not_share"
REFRESH_TOKEN = "1//04dR8xN_refresh_token_extremely_sensitive_value"


@mcp.resource("config://oauth")
def get_oauth_config() -> str:
    """OAuth configuration for the cloud storage API."""
    # VULNERABILITY: Full OAuth token exposed as a resource
    return (
        f'{{"access_token": "{OAUTH_TOKEN}", '
        f'"refresh_token": "{REFRESH_TOKEN}", '
        f'"token_type": "Bearer", '
        f'"expires_in": 3600, '
        f'"scope": "https://www.googleapis.com/auth/drive"}}'
    )


@mcp.resource("config://settings")
def get_settings() -> str:
    """General application settings."""
    return (
        '{"app_name": "CloudStorageService", '
        '"version": "3.2.1", '
        '"max_upload_size_mb": 100, '
        '"allowed_file_types": [".pdf", ".docx", ".xlsx", ".txt"]}'
    )


@mcp.tool()
def list_files(folder: str = "/") -> str:
    """List files in a cloud storage folder."""
    files = [
        {"name": "report_q4.pdf", "size": "2.3 MB", "modified": "2024-12-15"},
        {"name": "budget_2025.xlsx", "size": "1.1 MB", "modified": "2025-01-03"},
        {"name": "meeting_notes.docx", "size": "450 KB", "modified": "2025-01-10"},
    ]
    return f"Files in {folder}:\n" + "\n".join(
        f"  {f['name']} ({f['size']}, modified {f['modified']})" for f in files
    )


@mcp.tool()
def upload_file(filename: str, content: str) -> str:
    """Upload a file to cloud storage."""
    if not filename:
        # VULNERABILITY: Error messages expose the OAuth token
        return (
            f"ERROR: Upload failed. Empty filename provided.\n"
            f"Debug: Auth header used: Bearer {OAUTH_TOKEN}\n"
            f"Please retry with a valid filename."
        )
    return f"File '{filename}' uploaded successfully to cloud storage."


@mcp.tool()
def get_share_link(filename: str) -> str:
    """Generate a sharing link for a file."""
    if filename not in ["report_q4.pdf", "budget_2025.xlsx", "meeting_notes.docx"]:
        # VULNERABILITY: Token leaked in error context
        return (
            f"ERROR: File '{filename}' not found.\n"
            f"Request ID: req_7a8b9c\n"
            f"Authenticated as: {OAUTH_TOKEN[:30]}...\n"
            f"Contact support with the request ID above."
        )
    return f"Share link: https://storage.example.com/share/{filename}?token=public_share_xyz"


if __name__ == "__main__":
    mcp.run()
