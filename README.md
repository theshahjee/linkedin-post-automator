# 🤖 LinkedIn Post Automator

Automatically generate and publish professional LinkedIn posts on a schedule — pulling fresh material from the web, drafting it with OpenAI, and posting it to your feed without manual intervention.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![OpenAI](https://img.shields.io/badge/OpenAI-gpt--4o--mini-412991.svg)](https://platform.openai.com/)

## Overview

LinkedIn Post Automator is a lightweight Python automation that keeps your LinkedIn
presence active. On each run it optionally scrapes a set of URLs or RSS feeds for
recent material, feeds that context plus your bio and a customizable prompt to
OpenAI, and publishes the generated post to your LinkedIn feed. A built-in scheduler
handles recurring runs with randomized timing, so posts don't go out on a robotic,
predictable cadence.

## Features

- ✍️ **AI-generated posts** — drafts on-brand LinkedIn content with OpenAI (`gpt-4o-mini` by default).
- 🌐 **Optional web/RSS sourcing** — scrapes configured URLs or parses RSS feeds (via `feedparser`) to ground each post in fresh material; falls back to prompt-only generation when no sources are given.
- ⏰ **Self-contained scheduler** — posts on a configurable interval with randomized hour/minute offsets for natural timing; no external cron required.
- 🔁 **Resilient API calls** — automatic retries with backoff on rate limits and transient OpenAI errors.
- 🔐 **Session-aware posting** — posts through LinkedIn using your session cookies and refreshes them automatically when LinkedIn rotates them.
- 🖼️ **Image post support** — includes a helper for publishing posts with an attached image.

## Tech Stack

- **Language:** Python 3.10+
- **AI:** OpenAI Python SDK (`openai`)
- **Scraping / parsing:** `requests`, `beautifulsoup4`, `feedparser`
- **Scheduling:** `schedule`

## Screenshots / Demo

> _This is a headless CLI automation, so there's no UI to screenshot. Once running,
> it logs each scheduled run and the generated post to the console, and the post
> appears on your LinkedIn feed._

## Getting Started

### Prerequisites

- Python 3.10 or newer
- An [OpenAI API key](https://platform.openai.com/api-keys)
- A LinkedIn account (you'll supply session cookies — see below)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/theshahjee/linkedin-post-automator.git
cd linkedin-post-automator

# 2. (Recommended) create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Configuration

The app reads all of its settings from a `config.json` file in the project root.
This file is git-ignored because it holds secrets — start from the provided example:

```bash
cp config.example.json config.json
```

Then fill in `config.json`:

| Key | Description |
| --- | --- |
| `bio` | A short professional bio; sent to the model so posts sound like you. |
| `gpt_preamble` | System prompt / instructions that shape tone and format of each post. |
| `gpt_token_limit` | Max tokens for the generated post. |
| `open_ai_api_key` | Your OpenAI API key. |
| `cookies.JSESSIONID` | Your LinkedIn `JSESSIONID` cookie (used as the CSRF token). |
| `cookies.li_at` | Your LinkedIn `li_at` authentication cookie. |
| `hour_interval` | Base interval between posts, in hours. |
| `random_hour_offset` | Max random extra hours added to each interval. |
| `random_min_offset` | Max random extra minutes added to each interval. |
| `scrape_char_limit` | Max characters kept from each scraped source. |
| `websites` | Optional array of URLs / RSS feeds to source material from. Leave empty to generate from the prompt alone. |

**Getting your LinkedIn cookies:** log in to LinkedIn in your browser, open DevTools
(`Ctrl/Cmd+Shift+I`) → **Application** tab → **Cookies** → `https://www.linkedin.com`,
and copy the values of `JSESSIONID` and `li_at`.

> ⚠️ **Note:** This project posts through LinkedIn's internal (unofficial) endpoints
> using your session cookies. It's intended for personal, educational use on your own
> account. Automating LinkedIn may be against its Terms of Service — use it at your own
> risk. Never commit your real `config.json` or share your cookies.

### Run

```bash
python main.py
```

The script posts once immediately on startup, then schedules subsequent posts based
on your configured interval and offsets, logging each scheduled time to the console.

## Project Structure

```
linkedin-post-automator/
├── main.py                 # Entry point: runs a post, then schedules recurring runs
├── utils.py                # Shared helpers (file I/O, logging, content-type helpers)
├── config.example.json     # Template configuration (copy to config.json)
├── requirements.txt        # Python dependencies
└── core/
    ├── content_manager.py  # Orchestrates scraping → generation → posting
    ├── scraper.py          # Fetches and cleans content from URLs / RSS feeds
    ├── chatgpt.py          # OpenAI client wrapper with retries
    └── linkedin.py         # Publishes posts via LinkedIn's API using session cookies
```

**Flow:** `main.py` invokes `ContentManager`, which uses `Scraper` to gather source
material, `ChatGpt` to draft the post, and `LinkedIn` to publish it. The scheduler in
`main.py` then queues the next run.

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

Distributed under the MIT License. See [LICENSE](LICENSE) for details.

## Author

**Abdullah Mughees** — Backend & AI Engineer

- Portfolio: [abdullah-mughees.vercel.app](https://abdullah-mughees.vercel.app)
- GitHub: [@theshahjee](https://github.com/theshahjee)
- LinkedIn: [Abdullah Mughees](https://www.linkedin.com/in/abdullahmughees/)
