# CrewAI LinkedIn Content System

A four-agent CrewAI pipeline that researches a topic and produces a
ready-to-publish LinkedIn post, plus an accompanying image prompt.

## How it works

Four agents run sequentially, each handing its output to the next:

1. **Web Researcher** — searches the web (DuckDuckGo) for current facts
   and developments on the given topic.
2. **YouTube Researcher** — searches YouTube for what creators are
   currently saying about the topic, to find angles worth engaging with.
3. **LinkedIn Content Writer** — takes both research outputs and writes
   a full LinkedIn post: a strong hook, a clear point of view, and a
   closing question to drive engagement.
4. **Visual Content Creator** — writes a specific image prompt based on
   the post and generates an accompanying image (DALL-E 3).

All agents run on **Groq's `llama-3.3-70b-versatile`** for fast,
low-cost inference.

## Stack

- [CrewAI](https://www.crewai.com/) — multi-agent orchestration
- [Groq](https://groq.com/) — LLM inference
- DuckDuckGo Search — free web + video search, no API key required
- OpenAI (DALL-E 3) — optional image generation

## Setup

```bash
git clone <your-repo-url>
cd linkedin-content-system
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env       # then add your GROQ_API_KEY
```

## Usage

```bash
python main.py "the future of AI automation in small businesses"
```

Or run it with no arguments and it'll prompt you for a topic.

Output is printed to the console and saved as a markdown file in
`output/`.

## Notes on building this

- Groq is used via CrewAI's `LLM` class with the `groq/<model>` prefix,
  which requires `litellm` installed alongside `crewai` — this isn't
  obvious from the CrewAI docs and will fail silently as an import
  error if `litellm` is missing.
- Image generation is optional: if `OPENAI_API_KEY` isn't set, that
  agent still runs and reports that generation was skipped, instead of
  crashing the whole crew.
- Web and video search both use DuckDuckGo instead of a paid search
  API, keeping the project runnable on free-tier accounts end to end
  except for the (optional) image generation step.

## License

MIT
