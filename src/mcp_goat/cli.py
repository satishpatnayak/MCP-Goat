"""MCP Goat CLI - launcher for deliberately vulnerable MCP servers."""

import json
import sys

import click
from rich.console import Console
from rich.markdown import Markdown
from rich.table import Table

from mcp_goat.registry import registry

console = Console()

BANNER = """
[bold red]
 __  __  ____ ____     ____             _
|  \\/  |/ ___|  _ \\   / ___| ___   __ _| |_
| |\\/| | |   | |_) | | |  _ / _ \\ / _` | __|
| |  | | |___|  __/  | |_| | (_) | (_| | |_
|_|  |_|\\____|_|      \\____|\\___/ \\__,_|\\__|
[/bold red]
[bold yellow]A deliberately vulnerable MCP application for learning MCP security[/bold yellow]
[dim]Based on the OWASP MCP Top 10[/dim]
"""

WARNING = (
    "[bold red]WARNING:[/bold red] This application contains intentionally "
    "vulnerable servers. Do NOT expose to untrusted networks."
)


@click.group()
def main():
    """MCP Goat - Learn MCP security through hands-on exercises."""
    registry.discover()


@main.command()
@click.option("--category", "-c", default=None, help="Filter by category (e.g. mcp01)")
@click.option(
    "--difficulty", "-d", default=None,
    type=click.Choice(["beginner", "intermediate", "advanced"], case_sensitive=False),
    help="Filter by difficulty",
)
def list(category, difficulty):
    """List all available challenges."""
    console.print(BANNER)

    challenges = registry.list_all()

    if category:
        challenges = [c for c in challenges if c.metadata.id.startswith(category.lower())]
    if difficulty:
        from mcp_goat.framework.challenge import Difficulty
        diff_enum = Difficulty(difficulty.lower())
        challenges = [c for c in challenges if c.metadata.difficulty == diff_enum]

    if not challenges:
        console.print("[yellow]No challenges found matching your filters.[/yellow]")
        return

    table = Table(title="MCP Goat Challenges", show_lines=True)
    table.add_column("ID", style="cyan", no_wrap=True)
    table.add_column("Title", style="white")
    table.add_column("Category", style="green")
    table.add_column("Difficulty", style="yellow")
    table.add_column("Transport", style="dim")

    for c in challenges:
        diff_color = {
            "beginner": "green",
            "intermediate": "yellow",
            "advanced": "red",
        }.get(c.metadata.difficulty.value, "white")

        table.add_row(
            c.metadata.id,
            c.metadata.title,
            c.metadata.category,
            f"[{diff_color}]{c.metadata.difficulty.value}[/{diff_color}]",
            c.metadata.transport,
        )

    console.print(table)
    console.print(f"\n[dim]Total: {len(challenges)} challenges[/dim]")
    console.print("[dim]Use 'mcp-goat info <id>' for details or 'mcp-goat run <id>' to start[/dim]")


@main.command()
@click.argument("challenge_id")
def info(challenge_id):
    """Show details for a specific challenge."""
    challenge = registry.get(challenge_id)
    if not challenge:
        console.print(f"[red]Challenge '{challenge_id}' not found.[/red]")
        console.print("[dim]Use 'mcp-goat list' to see available challenges.[/dim]")
        sys.exit(1)

    m = challenge.metadata
    console.print(f"\n[bold cyan]{m.id}[/bold cyan] - [bold]{m.title}[/bold]")
    console.print(f"[green]Category:[/green] {m.category}")
    console.print(f"[yellow]Difficulty:[/yellow] {m.difficulty.value}")
    console.print(f"[dim]Transport:[/dim] {m.transport}")
    console.print(f"[dim]OWASP Ref:[/dim] {m.owasp_ref}")
    console.print(f"\n[bold]Description:[/bold]\n{m.description}")
    console.print(f"\n[bold]Objective:[/bold]\n{m.objective}")
    console.print(f"\n[dim]Use 'mcp-goat exercise {m.id}' for guided instructions[/dim]")
    console.print(f"[dim]Use 'mcp-goat run {m.id}' to start the vulnerable server[/dim]")


@main.command()
@click.argument("challenge_id")
def exercise(challenge_id):
    """Display the guided exercise instructions for a challenge."""
    challenge = registry.get(challenge_id)
    if not challenge:
        console.print(f"[red]Challenge '{challenge_id}' not found.[/red]")
        sys.exit(1)

    content = challenge.get_exercise()
    console.print(Markdown(content))


@main.command()
@click.argument("challenge_id")
@click.option("--sse", is_flag=True, help="Use SSE transport instead of stdio")
@click.option("--port", "-p", default=8000, help="Port for SSE transport (default: 8000)")
def run(challenge_id, sse, port):
    """Start a vulnerable MCP server for a challenge."""
    challenge = registry.get(challenge_id)
    if not challenge:
        console.print(f"[red]Challenge '{challenge_id}' not found.[/red]")
        console.print("[dim]Use 'mcp-goat list' to see available challenges.[/dim]")
        sys.exit(1)

    m = challenge.metadata

    console.print(BANNER, highlight=False)
    console.print(WARNING)
    console.print()
    console.print(f"[bold cyan]Challenge:[/bold cyan] {m.title} ({m.id})")
    console.print(f"[bold green]Category:[/bold green] {m.category}")
    console.print(f"[bold yellow]Difficulty:[/bold yellow] {m.difficulty.value}")

    transport = "sse" if sse else m.transport

    if transport == "stdio":
        config = json.dumps(
            {
                "mcpServers": {
                    f"mcp-goat-{m.id}": {
                        "command": "mcp-goat",
                        "args": ["run", m.id],
                    }
                }
            },
            indent=2,
        )
        console.print(f"\n[bold]To connect, add this to your LLM client config:[/bold]")
        console.print(f"[dim]{config}[/dim]")
        console.print(f"\n[bold]Or use MCP Inspector:[/bold]")
        console.print(f"[dim]  npx @modelcontextprotocol/inspector mcp-goat run {m.id}[/dim]")
    else:
        console.print(f"\n[bold]SSE server starting on port {port}...[/bold]")
        console.print(f"[dim]  URL: http://127.0.0.1:{port}[/dim]")

    console.print(f"\n[dim]Run 'mcp-goat exercise {m.id}' in another terminal for guided instructions[/dim]")
    console.print("[dim]Server running... Press Ctrl+C to stop.[/dim]\n")

    server = challenge.create_server()

    if transport == "sse":
        server.run(transport="sse", host="127.0.0.1", port=port)
    else:
        server.run()


@main.command()
@click.argument("challenge_id")
@click.option(
    "--format", "-f", "fmt",
    type=click.Choice(["claude-desktop", "cursor", "json"], case_sensitive=False),
    default="claude-desktop",
    help="Config format (default: claude-desktop)",
)
def config(challenge_id, fmt):
    """Print LLM client config snippet for a challenge."""
    challenge = registry.get(challenge_id)
    if not challenge:
        console.print(f"[red]Challenge '{challenge_id}' not found.[/red]")
        sys.exit(1)

    snippet = challenge.get_config_snippet()
    console.print(json.dumps(snippet, indent=2))


if __name__ == "__main__":
    main()
