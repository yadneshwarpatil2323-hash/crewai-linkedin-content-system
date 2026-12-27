# LinkedIn draft assistant with CrewAI

A Python command-line project that turns one topic into research notes, a LinkedIn draft and a visual brief. Four agents run sequentially using Groq's `groq/openai/gpt-oss-20b` model. Publishing stays with the author.

[Agent definitions](crew.py) · [Search and image tools](tools.py) · [Command-line entry point](main.py) · [Example brief](examples/brief.md)

## What each agent does

| Step | Input | Output |
| --- | --- | --- |
| 1. Web researcher | Topic and DuckDuckGo web results | Research notes with source links where available |
| 2. Video researcher | Topic and DuckDuckGo video results | Angles and video titles for the writer to consider |
| 3. Writer | Both research tasks, passed as explicit context | A draft aiming for 150–250 words, a closing question and up to three hashtags |
| 4. Visual creator | Writer's draft | An image prompt and the image tool's status |

The video search uses metadata and may include sites beyond YouTube. It does not transcribe videos. Check sources and factual claims before publishing.

## Run locally

Use a Python virtual environment and a Groq API key. Python 3.11 is a suggested starting point. The pinned packages are listed in [requirements.txt](requirements.txt).

```bash
git clone https://github.com/yadneshwarpatil2323-hash/crewai-linkedin-content-system.git
cd crewai-linkedin-content-system
python -m venv .venv
```

| Shell | Activate | Create local configuration |
| --- | --- | --- |
| macOS / Linux | `source .venv/bin/activate` | `cp .env.example .env` |
| Windows PowerShell | `.\\.venv\\Scripts\\Activate.ps1` | `Copy-Item .env.example .env` |

For a fresh checkout, copy the template once. If you have a local `.env`, keep it. Set `GROQ_API_KEY` in that file and keep it out of version control. Leave `OPENAI_API_KEY` unset.

```bash
python -m pip install -r requirements.txt
python main.py "When should a cafe automate reservation reminders?"
```

You can also run `python main.py` to enter the topic interactively. Live runs contact external search and model providers and may use paid quota.

## Finding the draft

Inspect the writer task in the verbose console output. The CLI prints and saves the crew's final result to `output/post_YYYYMMDD_HHMMSS.md`. The visual agent runs last, so the saved file may contain only the visual brief and image status. Save the writer's draft separately if you need it.

**Image generation is unavailable with the current tool.** It calls [DALL·E 3](https://developers.openai.com/api/docs/models/dall-e-3), which OpenAI has retired. With no OpenAI key, the tool returns a skip message. The visual agent can still write a prompt.

## Verification and limits

- **Offline checks with mocked dependencies** covered the missing Groq key, a blank interactive topic, the four-task sequence, image skipping and writing a simulated result to disk. These checks do not verify live provider access or dependency installation.
- **For a live review**, inspect the search results before relying on the draft. The tools return text on search failures, so the crew may continue without usable evidence.
- **Check the saved file** against the writer's output, then review word count, links and unsupported claims. See the [sample review](examples/brief.md).

## License

MIT
