"""
Custom tools used by the crew's agents.

- web_search_tool     -> free web search via DuckDuckGo (no API key needed)
- youtube_search_tool -> free YouTube search via DuckDuckGo's video search
- image_generation_tool -> generates an image with OpenAI's image API
                           (needs OPENAI_API_KEY, this one is NOT free)
"""

import os
from crewai.tools import tool
from duckduckgo_search import DDGS
from openai import OpenAI


@tool("Web Search")
def web_search_tool(query: str) -> str:
    """
    Searches the web for a given query and returns the top results
    (title, snippet, and URL for each). Use this to research a topic
    before writing about it.
    """
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=5))
        if not results:
            return f"No web results found for '{query}'."

        formatted = []
        for i, r in enumerate(results, start=1):
            formatted.append(
                f"{i}. {r.get('title', 'No title')}\n"
                f"   {r.get('body', '')}\n"
                f"   Source: {r.get('href', '')}"
            )
        return "\n\n".join(formatted)
    except Exception as e:
        return f"Web search failed: {e}"


@tool("YouTube Search")
def youtube_search_tool(query: str) -> str:
    """
    Searches YouTube for videos relevant to the given query and returns
    the top results (title, channel, and URL for each). Use this to find
    what creators are currently saying about a topic.
    """
    try:
        with DDGS() as ddgs:
            results = list(ddgs.videos(query, max_results=5))
        if not results:
            return f"No YouTube results found for '{query}'."

        formatted = []
        for i, r in enumerate(results, start=1):
            formatted.append(
                f"{i}. {r.get('title', 'No title')}\n"
                f"   Uploader: {r.get('uploader', 'Unknown')}\n"
                f"   URL: {r.get('content', r.get('embed_url', ''))}"
            )
        return "\n\n".join(formatted)
    except Exception as e:
        return f"YouTube search failed: {e}"


@tool("Image Generation")
def image_generation_tool(prompt: str) -> str:
    """
    Generates an image from a text prompt using OpenAI's image model
    and returns the image URL. Use this to create a visual to accompany
    the LinkedIn post. Requires OPENAI_API_KEY to be set.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return (
            "Image generation skipped: OPENAI_API_KEY is not set in .env. "
            "Add it if you want an actual image generated."
        )
    try:
        client = OpenAI(api_key=api_key)
        response = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="1024x1024",
            quality="standard",
            n=1,
        )
        return response.data[0].url
    except Exception as e:
        return f"Image generation failed: {e}"
