"""Main agent orchestrator — Claude-powered agentic loop with tool use."""

from __future__ import annotations

import json
import os
from typing import AsyncIterator, Optional

import anthropic

from .prompts import SYSTEM_PROMPT
from .tools import AGENT_TOOLS
from ..pricing.fetcher import PricingFetcher
from ..providers.registry import ProviderRegistry, create_default_registry


class CloudDeployOrchestrator:
    """Orchestrates the Claude-powered deployment expert agent."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        fetcher: Optional[PricingFetcher] = None,
        registry: Optional[ProviderRegistry] = None,
        model: str = "claude-sonnet-4-20250514",
    ):
        self.client = anthropic.Anthropic(
            api_key=api_key or os.getenv("ANTHROPIC_API_KEY")
        )
        self.async_client = anthropic.AsyncAnthropic(
            api_key=api_key or os.getenv("ANTHROPIC_API_KEY")
        )
        self.fetcher = fetcher or PricingFetcher()
        self.registry = registry or create_default_registry()
        self.model = model
        self.conversation: list[dict] = []

    async def close(self) -> None:
        await self.fetcher.close()

    async def _handle_tool_call(self, tool_name: str, tool_input: dict) -> str:
        """Execute a tool call and return the result as a string."""
        try:
            if tool_name == "search_pricing":
                result = await self.fetcher.get_pricing(
                    provider=tool_input["provider"],
                    service=tool_input["service"],
                    region=tool_input.get("region", "us-east-1"),
                )
                return result.get("raw_data", json.dumps(result))

            elif tool_name == "compare_providers":
                result = await self.fetcher.compare_pricing(
                    service_type=tool_input["service_type"],
                    providers=tool_input["providers"],
                    requirements=tool_input.get("requirements", ""),
                )
                return result.get("raw_data", json.dumps(result))

            elif tool_name == "get_provider_info":
                # First check local provider data
                provider = self.registry.get(tool_input["provider"].lower())
                local_info = ""
                if provider:
                    local_info = json.dumps(provider.get_summary(), indent=2)
                    local_info = f"Local provider data:\n{local_info}\n\n"

                # Then fetch real-time info via Perplexity
                research = await self.fetcher.research(
                    f"{tool_input['provider']} {tool_input['topic']} current offerings and pricing"
                )
                return local_info + f"Real-time research:\n{research}"

            elif tool_name == "get_free_tiers":
                provider_slug = tool_input.get("provider", "")
                # Get local free tier data
                if provider_slug:
                    provider = self.registry.get(provider_slug.lower())
                    if provider:
                        ft = provider.get_free_tier()
                        local_info = f"Local data: {json.dumps(ft.model_dump(), indent=2)}\n\n"
                    else:
                        local_info = ""
                else:
                    free_tier_providers = self.registry.filter_by_free_tier()
                    summaries = []
                    for p in free_tier_providers:
                        ft = p.get_free_tier()
                        summaries.append({"provider": p.name, **ft.model_dump()})
                    local_info = f"Local free tier data:\n{json.dumps(summaries, indent=2)}\n\n"

                # Augment with real-time data
                result = await self.fetcher.get_free_tiers(
                    provider_slug if provider_slug else None
                )
                return local_info + f"Real-time research:\n{result.get('raw_data', '')}"

            elif tool_name == "search_gpu_pricing":
                # Local GPU data
                gpu_providers = self.registry.filter_by_gpu()
                local_gpu = []
                for p in gpu_providers:
                    for opt in p.get_gpu_options():
                        local_gpu.append(opt.model_dump())
                local_info = f"Local GPU data:\n{json.dumps(local_gpu, indent=2)}\n\n" if local_gpu else ""

                result = await self.fetcher.get_gpu_pricing(
                    tool_input.get("gpu_type", "")
                )
                return local_info + f"Real-time research:\n{result.get('raw_data', '')}"

            elif tool_name == "research_topic":
                return await self.fetcher.research(
                    tool_input["query"],
                    tool_input.get("context", ""),
                )

            elif tool_name == "get_provider_list":
                summaries = self.registry.get_summaries()
                return json.dumps(summaries, indent=2)

            else:
                return f"Unknown tool: {tool_name}"

        except Exception as e:
            return f"Tool error ({tool_name}): {str(e)}"

    async def chat(self, user_message: str) -> str:
        """Send a message and get a complete response (with tool use loop)."""
        self.conversation.append({"role": "user", "content": user_message})

        while True:
            response = await self.async_client.messages.create(
                model=self.model,
                max_tokens=4096,
                system=SYSTEM_PROMPT,
                tools=AGENT_TOOLS,
                messages=self.conversation,
            )

            # Collect assistant response
            assistant_content = response.content
            self.conversation.append({"role": "assistant", "content": assistant_content})

            # Check if we need to handle tool calls
            if response.stop_reason == "tool_use":
                tool_results = []
                for block in assistant_content:
                    if block.type == "tool_use":
                        result = await self._handle_tool_call(block.name, block.input)
                        tool_results.append({
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": result,
                        })

                self.conversation.append({"role": "user", "content": tool_results})
                continue

            # Extract text response
            text_parts = [block.text for block in assistant_content if hasattr(block, "text")]
            return "\n".join(text_parts)

    async def chat_stream(self, user_message: str) -> AsyncIterator[str]:
        """Send a message and stream the response. Handles tool use internally."""
        self.conversation.append({"role": "user", "content": user_message})

        while True:
            collected_content = []
            current_text = ""
            tool_uses = []

            async with self.async_client.messages.stream(
                model=self.model,
                max_tokens=4096,
                system=SYSTEM_PROMPT,
                tools=AGENT_TOOLS,
                messages=self.conversation,
            ) as stream:
                async for event in stream:
                    if hasattr(event, "type"):
                        if event.type == "content_block_delta":
                            if hasattr(event.delta, "text"):
                                yield event.delta.text
                                current_text += event.delta.text

                # Get the final message
                final_message = await stream.get_final_message()
                assistant_content = final_message.content
                self.conversation.append({"role": "assistant", "content": assistant_content})

                if final_message.stop_reason == "tool_use":
                    tool_results = []
                    for block in assistant_content:
                        if block.type == "tool_use":
                            yield f"\n🔍 _Researching: {block.name}..._\n"
                            result = await self._handle_tool_call(block.name, block.input)
                            tool_results.append({
                                "type": "tool_result",
                                "tool_use_id": block.id,
                                "content": result,
                            })

                    self.conversation.append({"role": "user", "content": tool_results})
                    continue

                break

    def reset_conversation(self) -> None:
        """Clear conversation history."""
        self.conversation = []
