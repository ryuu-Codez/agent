"""CLI entry point for the Cloud Deployment Expert Agent."""

from __future__ import annotations

import asyncio
import os
import sys

import click
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.table import Table
from rich.theme import Theme

load_dotenv()

console = Console(theme=Theme({
    "info": "cyan",
    "success": "green",
    "warning": "yellow",
    "error": "red bold",
}))


def _check_api_keys() -> bool:
    """Verify required API keys are set."""
    missing = []
    if not os.getenv("ANTHROPIC_API_KEY"):
        missing.append("ANTHROPIC_API_KEY")
    if not os.getenv("PERPLEXITY_API_KEY"):
        console.print("[warning]Warning: PERPLEXITY_API_KEY not set. Real-time pricing research will be limited.[/]")

    if "ANTHROPIC_API_KEY" in missing:
        console.print("[error]Error: ANTHROPIC_API_KEY is required. Set it in .env or as an environment variable.[/]")
        return False
    return True


@click.group()
@click.version_option(version="0.1.0", prog_name="cloud-deploy")
def cli():
    """CloudDeploy AI — Find the most cost-effective cloud deployment for your app."""
    pass


@cli.command()
def chat():
    """Interactive chat with the Cloud Deployment Expert Agent."""
    if not _check_api_keys():
        sys.exit(1)

    console.print(Panel.fit(
        "[bold cyan]CloudDeploy AI[/] — Cloud Deployment Expert\n"
        "Describe your app and I'll find the cheapest way to deploy it.\n"
        "Type [bold]quit[/] or [bold]exit[/] to leave. Type [bold]reset[/] to start over.",
        title="Welcome",
        border_style="cyan",
    ))

    async def _run_chat():
        from .agent.orchestrator import CloudDeployOrchestrator

        agent = CloudDeployOrchestrator()
        try:
            while True:
                try:
                    user_input = console.input("\n[bold green]You>[/] ").strip()
                except (EOFError, KeyboardInterrupt):
                    break

                if not user_input:
                    continue
                if user_input.lower() in ("quit", "exit", "q"):
                    break
                if user_input.lower() == "reset":
                    agent.reset_conversation()
                    console.print("[info]Conversation reset.[/]")
                    continue

                console.print()
                with console.status("[cyan]Thinking...[/]"):
                    response = await agent.chat(user_input)

                console.print(Panel(
                    Markdown(response),
                    title="[bold cyan]CloudDeploy AI[/]",
                    border_style="cyan",
                    padding=(1, 2),
                ))
        finally:
            await agent.close()

    asyncio.run(_run_chat())


@cli.command()
@click.option("--description", "-d", required=True, help="Describe your workload")
@click.option("--budget", "-b", type=float, default=None, help="Monthly budget in USD")
@click.option("--region", "-r", default=None, help="Preferred region")
def analyze(description: str, budget: float | None, region: str | None):
    """Quick analysis — describe your app and get deployment recommendations."""
    if not _check_api_keys():
        sys.exit(1)

    prompt = f"I need to deploy: {description}"
    if budget:
        prompt += f"\nMy monthly budget is ${budget}."
    if region:
        prompt += f"\nPreferred region: {region}."
    prompt += "\nGive me your top 3 most cost-effective deployment options with full cost breakdowns."

    async def _run():
        from .agent.orchestrator import CloudDeployOrchestrator

        agent = CloudDeployOrchestrator()
        try:
            with console.status("[cyan]Analyzing deployment options...[/]"):
                response = await agent.chat(prompt)
            console.print(Panel(
                Markdown(response),
                title="[bold cyan]Deployment Analysis[/]",
                border_style="cyan",
                padding=(1, 2),
            ))
        finally:
            await agent.close()

    asyncio.run(_run())


@cli.command()
@click.option("--providers", "-p", default=None, help="Comma-separated providers (e.g., aws,hetzner,digitalocean)")
@click.option("--workload", "-w", required=True, help="Workload type (e.g., '2 vCPU 4GB RAM VPS')")
def compare(providers: str | None, workload: str):
    """Compare pricing across cloud providers for a specific workload."""
    if not _check_api_keys():
        sys.exit(1)

    provider_list = providers.split(",") if providers else [
        "AWS", "GCP", "Hetzner", "DigitalOcean", "Vultr", "Linode", "Oracle Cloud"
    ]

    prompt = (
        f"Compare the pricing for {workload} across these providers: {', '.join(provider_list)}. "
        "Show a side-by-side comparison table with monthly costs, specs, and free tier options."
    )

    async def _run():
        from .agent.orchestrator import CloudDeployOrchestrator

        agent = CloudDeployOrchestrator()
        try:
            with console.status("[cyan]Comparing providers...[/]"):
                response = await agent.chat(prompt)
            console.print(Panel(
                Markdown(response),
                title="[bold cyan]Provider Comparison[/]",
                border_style="cyan",
                padding=(1, 2),
            ))
        finally:
            await agent.close()

    asyncio.run(_run())


@cli.command(name="free-tiers")
@click.option("--provider", "-p", default=None, help="Specific provider to check")
def free_tiers(provider: str | None):
    """Show free tier offerings across all cloud providers."""
    if not _check_api_keys():
        sys.exit(1)

    if provider:
        prompt = f"What free tier offerings does {provider} currently have? List all always-free services with limits."
    else:
        prompt = (
            "List all the best free tier offerings across ALL cloud providers. "
            "Include Oracle Cloud, AWS, GCP, Azure, Cloudflare, Vercel, Netlify, "
            "Railway, Render, Fly.io. Focus on always-free tiers. "
            "Show as a table with provider, service, free limits, and whether it's always-free."
        )

    async def _run():
        from .agent.orchestrator import CloudDeployOrchestrator

        agent = CloudDeployOrchestrator()
        try:
            with console.status("[cyan]Fetching free tier data...[/]"):
                response = await agent.chat(prompt)
            console.print(Panel(
                Markdown(response),
                title="[bold cyan]Free Tier Guide[/]",
                border_style="cyan",
                padding=(1, 2),
            ))
        finally:
            await agent.close()

    asyncio.run(_run())


@cli.command()
def providers():
    """List all supported cloud providers."""
    from .providers.registry import create_default_registry

    registry = create_default_registry()
    table = Table(title="Supported Cloud Providers", border_style="cyan")
    table.add_column("Provider", style="bold")
    table.add_column("Type", style="cyan")
    table.add_column("Free Tier", style="green")
    table.add_column("GPU", style="yellow")
    table.add_column("Cheapest Option", style="white")

    for provider in registry.list_all():
        summary = provider.get_summary()
        cheapest = summary.get("cheapest_compute")
        cheapest_str = (
            f"${cheapest['monthly_usd']:.2f}/mo ({cheapest['vcpus']} vCPU, {cheapest['ram_gb']}GB)"
            if cheapest else "N/A"
        )
        table.add_row(
            provider.name,
            provider.description[:30] if provider.description else "",
            "✓" if provider.has_free_tier else "—",
            "✓" if provider.supports_gpu else "—",
            cheapest_str,
        )

    console.print(table)


@cli.command()
def serve():
    """Start the web dashboard (FastAPI + React)."""
    import uvicorn
    console.print("[info]Starting CloudDeploy web dashboard on http://localhost:8000[/]")
    uvicorn.run(
        "cloud_deploy_agent.api.app:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )


if __name__ == "__main__":
    cli()
