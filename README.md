<div align="center">

<img src="assets/header.svg" alt="Naman Sinha, Python backend and agentic AI developer" width="100%"/>

[![LookOut](https://img.shields.io/badge/LookOut-try_it_live-7C3AED?style=for-the-badge)](https://trylookout.app)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-connect-6366F1?style=for-the-badge)](https://www.linkedin.com/in/naman-sinha-dev)
[![Email](https://img.shields.io/badge/Email-reach_out-8B5CF6?style=for-the-badge&logo=gmail&logoColor=white)](mailto:namananil2005@gmail.com)

</div>

## 👋 About

I build Python backends and AI agents, and I put them online where people can try them. Final-year B.E. Computer Engineering student (CGPA 8.71), two-time national hackathon finalist, open to **backend and AI engineering roles and internships**.

```yaml
building : LookOut, live at trylookout.app
focus    : [backend design, concurrency, agentic AI]
learning : [distributed systems, multi-agent orchestration]
open_to  : [backend roles, AI engineering roles, internships]
```

## 🚀 What I've built

### 📡 [LookOut](https://trylookout.app) · web-change monitoring agent
Describe what to watch in plain English. It alerts you on Telegram or email only when a change matters.

```mermaid
flowchart LR
    A[Your request] --> B[Scheduler] --> C[Scrape] --> D{Hash changed?}
    D -- No --> B
    D -- Yes --> E{LLM: does it matter?}
    E -- No --> B
    E -- Yes --> F[Alert]
```

`FastAPI` `React` `PostgreSQL` `Playwright` `Groq` `Docker` → [Code](https://github.com/NAS-24/Look_Out_Bot)

### 🧩 Credible · fact-checking browser extension
- Checks claims inside Google and Bing search results, with **15+ users**.
- Cut response latency by **87%** (30+ s → under 4 s).

`FastAPI` `Groq` `Tavily` `Manifest V3` → [Edge Store](https://microsoftedge.microsoft.com/addons/detail/credible-agentic-factch/glhckknhelfandbhbibnmdkpebacokpk) · [Demo](https://credible-website.vercel.app/) · [Code](https://github.com/NAS-24/Credible-FactChecker)

### 🛡️ Recon · web vulnerability scanner
- **7** concurrent scanners take scan time from 10–15 s to **2–3 s**.
- Built solo in 72 hours, with results streamed live over SSE.

`FastAPI` `asyncio` `Pydantic v2` → [Demo](https://devlynix-buildathon-vuln-scanner.vercel.app/) · [Code](https://github.com/NAS-24/devlynix-buildathon-vuln-scanner)

### 🌱 Green Signal · sustainability claim auditor
- A ReAct agent that checks brand claims against GOTS, B Corp and PETA data.
- Returns a **0–100** trust score. Built by a team of 4; I built the backend.

`LangGraph` `FastAPI` `Groq` `Tavily` `SQLite` → [Demo](https://green-signal-five.vercel.app/) · [Code](https://github.com/NAS-24/GreenSignal)

## 🔀 Merged open-source pull requests

| Project | What I fixed |
|---|---|
| [hydra-maintainer](https://github.com/AnthropicBots/hiero-bot-py) | Quoted a value in the config template |
| [hydra-maintainer](https://github.com/AnthropicBots/hiero-bot-py) | Relaxed the CSP on API docs pages outside production |
| [peacebot-ai](https://github.com/Tanyasharma71/peacebot-ai) | Cleared merge-conflict leftovers and invalid filenames |

## 🏁 Hackathons

| Event | Format | What I built |
|---|---|---|
| **MumbaiHacks 2025** | National finalist · 3,500+ participants | Credible |
| **Codelite 2.0**, Pune | National finalist · 24 hours | Green Signal |
| **Devlynix Buildathon 2.0** | Solo · 72 hours | Recon |

## ⚙️ Toolbox

<div align="center">

<img src="https://skillicons.dev/icons?i=python,fastapi,postgres,mongodb,sqlite,docker,js,react,java,git,vercel&perline=11" alt="Python, FastAPI, PostgreSQL, MongoDB, SQLite, Docker, JavaScript, React, Java, Git, Vercel"/>

**Agentic AI:** LangGraph · Groq · Gemini API · Tavily · Prompt engineering

</div>

## 📊 GitHub stats

<div align="center">
<img src="assets/stats.svg" alt="GitHub summary" width="49%"/>
<img src="assets/languages.svg" alt="Most used languages" width="49%"/>
</div>

## 🐍 Contributions

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/snake-dark.svg"/>
  <img src="assets/snake.svg" alt="Snake eating my contribution graph" width="100%"/>
</picture>
</div>

<div align="center">

*Ship it live, then make it fast.*

</div>
