# 🎨 AI-Powered Semantic Image Aggregator

> **A privacy-focused, local-first search engine that leverages Large Language Models to semantically enhance simple queries and aggregate copyright-free assets from multiple providers.**

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-009688?logo=fastapi&logoColor=white)
![Ollama](https://img.shields.io/badge/AI-Ollama%20Local-black?logo=ollama&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📖 Overview

This project implements a **Next-Gen Search System** that solves the "blank page problem" for image searching. instead of relying on exact keyword matching, it uses a local **Gemma3:4b** model running via **Ollama** to understand user intent, expand semantically, and generate optimized queries for stock photo engines.

Key capabilities:

- **Zero Cost**: Uses free tiers of Unsplash, Pexels, and Pixabay.
- **Privacy First**: All prompt engineering happens locally on your machine.
- **Resilient**: Built-in exponential backoff and circuit-breaking logic.

## 🏗️ Architecture

The system employs a **Micro-Orchestrator Pattern** where a central coordinator manages the AI context and parallel execution of search providers.

```mermaid
graph TD
    User[User Request] --> API[FastAPI Gateway]
    API --> Orch[Orchestrator]

    subgraph "Local AI Layer (Ollama)"
        Orch -->|Raw Query| IE[Intent Engine]
        IE -->|Enhanced Prompt| QG[Query Generator]
        QG -->|Optimized Keywords| Orch
    end

    subgraph "External Providers"
        Orch -->|Async Request| U[Unsplash API]
        Orch -->|Async Request| Pe[Pexels API]
        Orch -->|Async Request| Pi[Pixabay API]
    end

    U & Pe & Pi --> Agg[Aggregator]
    Agg --> Resp[Unified JSON Response]
```

## ✨ Key Features

### 🧠 Semantic Prompt Enhancement

Translates vague ideas into professional photography terms.

- **Input**: "sad girl"
- **AI Output**: _"cinematic portrait of a contemplative young woman looking out a rainy window, moody lighting, emotional atmosphere, 8k resolution"_

### 🛡️ Production-Grade Resilience

Implements robust error handling using the **Tenacity** library.

- **Exponential Backoff**: Automatically handles transient API failures (429/5xx).
- **Graceful Degradation**: If one provider fails, the system continues to serve results from others.

### ⚡ Async Aggregation

Leverages Python's `asyncio` for non-blocking concurrent execution, ensuring the slowest provider doesn't bottleneck the entire request.

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+**
- **[Ollama](https://ollama.com/)** running locally
- API Keys (Free) for Unsplash, Pexels, and Pixabay

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/ai-image-search.git
   cd ai-image-search
   ```

2. **Set up the Environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure API Keys**

   ```bash
   cp .env.example .env
   # Edit .env and paste your keys
   ```

4. **Pull the AI Model**

   ```bash
   ollama pull gemma3:4b
   ```

5. **Run the Server**
   ```bash
   uvicorn main:app --reload
   ```

## 🔌 API Reference

### Search Endpoint

```http
GET /search?q=cyberpunk city&improve=true
```

**Response Example:**

```json
{
  "original_query": "cyberpunk city",
  "improved_query": "futuristic neon-lit cityscape at night with rain, cyberpunk aesthetic, blade runner style...",
  "total_results": 15,
  "images": [
    {
      "source": "unsplash",
      "url": "https://images.unsplash.com/...",
      "author": "Photographer Name",
      "license": "Unsplash License (Free)"
    }
  ]
}
```

## 🛠️ Technology Stack

- **Framework**: FastAPI (High performance, easy documentation)
- **AI/LLM**: Ollama + Gemma3 (Local inference)
- **HTTP Client**: HTTPX (Async support)
- **Resilience**: Tenacity (Retry logic)
- **Validation**: Pydantic (Data integrity)

---

_Built with ❤️ by [Your Name]_
