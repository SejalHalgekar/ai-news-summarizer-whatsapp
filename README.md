# 📰 AI News Summarizer Agent with WhatsApp Integration

**An AI-powered multi-agent system that fetches, filters, summarizes and delivers news through WhatsApp.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![AI](https://img.shields.io/badge/AI-Multi--Agent-blueviolet?style=for-the-badge)
![WhatsApp](https://img.shields.io/badge/WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

---

## ✨ Overview

The AI News Summarizer Agent is a Python-based multi-agent application designed to automate the process of collecting and delivering news.

The system uses specialized agents to fetch news articles, filter relevant content, generate concise summaries and send the summarized news through WhatsApp.

## 🚀 Features

- **Automated News Fetching:** Retrieves news articles.
- **News Filtering:** Filters articles based on relevance.
- **AI-Powered Summarization:** Generates concise news summaries.
- **WhatsApp Integration:** Delivers summarized news through WhatsApp.
- **Multi-Agent Architecture:** Divides the workflow into specialized agents.

## 🤖 AI Agents

| Agent | Responsibility |
|---|---|
| NewsFetcherAgent | Fetches news articles |
| NewsFilterAgent | Filters relevant news |
| NewsSummarizerAgent | Generates concise summaries |
| WhatsAppSenderAgent | Sends news summaries through WhatsApp |

## 🏗️ System Workflow

```text
News Sources
     |
     v
News Fetcher Agent
     |
     v
News Filter Agent
     |
     v
News Summarizer Agent
     |
     v
WhatsApp Sender Agent
     |
     v
Summarized News Delivery
```

## 🛠️ Tech Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Architecture | Multi-Agent System |
| Integration | WhatsApp |
| Version Control | Git and GitHub |

## 📁 Project Structure

```text
ai-news-summarizer-whatsapp/
│
├── agents/
│   ├── news_fetcher.py
│   ├── news_filter.py
│   ├── news_summarizer.py
│   ├── whatsapp_sender.py
│   └── __init__.py
│
├── config.py
├── main.py
└── README.md
```

## ⚙️ Getting Started

### Prerequisites

- Python 3
- pip
- Required API credentials and configuration, if applicable

### Installation

Clone the repository:

```bash
git clone https://github.com/SejalHalgekar/ai-news-summarizer-whatsapp.git
cd ai-news-summarizer-whatsapp
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
ven
