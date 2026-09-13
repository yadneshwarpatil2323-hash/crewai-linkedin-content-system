"""
Defines the four agents, their tasks, and assembles them into a Crew.

Agents:
1. web_researcher      -> gathers background info and current context
2. youtube_researcher  -> finds what creators/influencers are saying
3. linkedin_writer     -> turns the research into a LinkedIn post
4. image_creator       -> generates an accompanying image prompt + image
"""

import os
import crewai.llms.cache as _crewai_cache

_crewai_cache.mark_cache_breakpoint = lambda msg: msg

from crewai import Agent, Task, Crew, Process, LLM
from tools import web_search_tool, youtube_search_tool, image_generation_tool

# Single shared LLM config, using Groq (free tier friendly).
# Model string format for CrewAI's LLM class: "groq/<model-name>"
llm = LLM(
    model="groq/openai/gpt-oss-20b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7,
    max_retries=5,
)


def build_crew(topic: str) -> Crew:
    # ---- Agents ----
    web_researcher = Agent(
        role="Web Researcher",
        goal=f"Find current, accurate background information and recent "
             f"developments about: {topic}",
        backstory=(
            "You are a meticulous research analyst who scans the web for "
            "credible, up-to-date information. You separate facts from "
            "hype and always note where information comes from."
        ),
        tools=[web_search_tool],
        llm=llm,
        verbose=True,
    )

    youtube_researcher = Agent(
        role="YouTube Researcher",
        goal=f"Find out what creators and influencers are currently saying "
             f"about: {topic}",
        backstory=(
            "You track YouTube trends and creator commentary closely. "
            "You identify the angles and opinions currently getting "
            "engagement, so content can be positioned to stand out."
        ),
        tools=[youtube_search_tool],
        llm=llm,
        verbose=True,
    )

    linkedin_writer = Agent(
        role="LinkedIn Content Writer",
        goal="Write an engaging, professional LinkedIn post based on the "
             "research provided",
        backstory=(
            "You are a LinkedIn ghostwriter known for posts that get read "
            "to the end. You write in a direct, confident voice, avoid "
            "corporate cliches and excessive hashtags, and always lead "
            "with a hook in the first line."
        ),
        llm=llm,
        verbose=True,
    )

    image_creator = Agent(
        role="Visual Content Creator",
        goal="Create a strong, specific image prompt and generate an "
             "accompanying image for the LinkedIn post",
        backstory=(
            "You are a visual designer who translates written ideas into "
            "clear, concrete image prompts, then generates the image."
        ),
        tools=[image_generation_tool],
        llm=llm,
        verbose=True,
    )

    # ---- Tasks ----
    web_research_task = Task(
        description=(
            f"Research the topic '{topic}' using the Web Search tool. "
            "Summarize the 3-5 most relevant and current facts, "
            "statistics, or developments. Note sources where possible."
        ),
        expected_output=(
            "A concise research summary (5-8 bullet points) with key "
            "facts about the topic and their sources."
        ),
        agent=web_researcher,
    )

    youtube_research_task = Task(
        description=(
            f"Research '{topic}' using the YouTube Search tool. "
            "Identify what angles, opinions, or takes are currently "
            "getting attention from creators on this topic."
        ),
        expected_output=(
            "A short summary (3-5 bullet points) of the current YouTube "
            "conversation/angles on this topic, with video titles noted."
        ),
        agent=youtube_researcher,
    )

    writing_task = Task(
        description=(
            f"Using the web research and YouTube research provided, write "
            f"a LinkedIn post about '{topic}'. The post must: start with "
            "a strong one-line hook, be 150-250 words, use short "
            "paragraphs (1-3 lines each), include a clear point of view "
            "(not just a summary of facts), and end with a question or "
            "call-to-engagement. Do not use more than 3 hashtags."
        ),
        expected_output="The final LinkedIn post, ready to publish.",
        agent=linkedin_writer,
        context=[web_research_task, youtube_research_task],
    )

    image_task = Task(
        description=(
            "Based on the LinkedIn post written, create one specific, "
            "visual image prompt (describe scene, style, mood in detail) "
            "that would work well as the accompanying image for this "
            "post. Then use the Image Generation tool to generate it."
        ),
        expected_output=(
            "The image prompt used, and the resulting image URL (or a "
            "clear note if image generation was skipped/failed)."
        ),
        agent=image_creator,
        context=[writing_task],
    )

    return Crew(
        agents=[web_researcher, youtube_researcher, linkedin_writer, image_creator],
        tasks=[web_research_task, youtube_research_task, writing_task, image_task],
        process=Process.sequential,
        verbose=True,
    )
