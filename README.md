 <h1 align="center">📰 AI News Summarizer Agent with WhatsApp Integration</h1>

<p align="center">
  <strong>An AI-powered multi-agent system that fetches, filters, summarizes and delivers news through WhatsApp.</strong>
</p>

<p align="center">
  <img src="news-media.webp" width="500" alt="News Media"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/AI-Multi--Agent-blueviolet?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white"/>
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white"/>
</p>

<hr/>

<h2>✨ Overview</h2>

The AI News Summarizer Agent is a Python-based multi-agent application designed to automate the process of collecting and delivering news.

The system uses specialized agents to fetch news articles, filter relevant content, generate concise summaries and send the summarized news through WhatsApp.

<p align="center">
  <img src="news-reader.webp" width="45%" alt="Newspaper Reader"/>
  <img src="postman.jpeg" width="45%" alt="Postman Illustration"/>
</p>

The project focuses on automating news consumption and making information delivery more convenient.

<h2>🚀 Features</h2>

- **Automated News Fetching:** Retrieves news articles.
- **News Filtering:** Filters articles based on relevance.
- **AI-Powered Summarization:** Generates concise news summaries.
- **WhatsApp Integration:** Delivers summarized news through WhatsApp.
- **Multi-Agent Architecture:** Divides the workflow into specialized agents.

<h2>🤖 AI Agents</h2>

| Agent | Responsibility |
|---|---|
| NewsFetcherAgent | Fetches news articles |
| NewsFilterAgent | Filters relevant news |
| NewsSummarizerAgent | Generates concise summaries |
| WhatsAppSenderAgent | Sends news summaries through WhatsApp |

<h2>🏗️ System Workflow</h2>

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

<h2>🛠️ Tech Stack</h2>

| Category | Technology |
|---|---|
| Programming Language | Python |
| Architecture | Multi-Agent System |
| Integration | WhatsApp |
| Version Control | Git and GitHub |

<h2>📁 Project Structure</h2>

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
├── news-media.webp
├── news-reader.webp
├── postman.jpeg
├── config.py
├── main.py
└── README.md
```

<h2>⚙️ Getting Started</h2>

<h3>Prerequisites</h3>

- Python 3
- pip
- Required API credentials and configuration, if applicable

<h3>Installation</h3>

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
venv\Scripts\activate
```

Install dependencies (if `requirements.txt` is present):

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

<hr/>

<h2>👩‍💻 Project Author</h2>

**Sejal Halgekar**

- GitHub: [SejalHalgekar](https://github.com/SejalHalgekar)

<hr/>

<p align="center">
  <strong>Making news consumption smarter, simpler and more accessible. 📰</strong>
  <br/>
  ⭐ If you found this project useful, consider giving it a star!
</p>
