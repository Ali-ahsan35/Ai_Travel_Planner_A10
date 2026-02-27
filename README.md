# 🌍 AI Travel Planner — Multi-Agent CrewAI System

An intelligent multi-agent travel planning system built with **CrewAI**, **Serper Dev API**, and **Groq LLM**. Given a destination, travel dates, budget, and preferences, the system automatically researches, plans, budgets, and validates a complete travel itinerary.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Agents](#agents)
- [Tools](#tools)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Project](#running-the-project)
- [Example Output](#example-output)
- [Analysis](#analysis)

---

## Overview

| | |
|---|---|
| **Framework** | CrewAI (Python) |
| **LLM** | Groq — `meta-llama/llama-4-scout-17b-16e-instruct` |
| **Search API** | Serper Dev API |
| **Output Format** | Markdown |
| **Agents** | 4 |

**Input:**
- Destination
- Travel dates
- Total budget
- Preferences (optional)

**Output:**
- Destination overview
- Budget breakdown
- Day-wise itinerary
- Validation summary

---

## Architecture

```
User Input
    ↓
Crew Manager (CrewAI Sequential Process)
    ↓
┌─────────────────────────────────────────┐
│  Agent 1: Destination Researcher        │
│  → Uses Serper API to find attractions  │
│    culture, transport, food, tips       │
└─────────────────┬───────────────────────┘
                  ↓
┌─────────────────────────────────────────┐
│  Agent 2: Budget Planner                │
│  → Searches real prices via Serper      │
│  → Calculates budget using Calculator   │
└─────────────────┬───────────────────────┘
                  ↓
┌─────────────────────────────────────────┐
│  Agent 3: Itinerary Designer            │
│  → Creates day-by-day plan              │
│  → Uses research + budget as context    │
└─────────────────┬───────────────────────┘
                  ↓
┌─────────────────────────────────────────┐
│  Agent 4: Validation Agent              │
│  → Verifies budget accuracy             │
│  → Checks itinerary consistency         │
│  → Compiles final structured output     │
└─────────────────┬───────────────────────┘
                  ↓
         Final Travel Plan
         (output/travel_plan.md)
```

---

## Agents

| Agent | Role | Tools |
|-------|------|-------|
| Destination Researcher | Finds attractions, culture, transport, food | Serper Search |
| Budget Planner | Estimates real costs, calculates breakdown | Serper Search + Calculator |
| Itinerary Designer | Creates day-by-day schedule | Serper Search |
| Validation Agent | Validates and compiles final plan | Calculator |

---

## Tools

### 1. SerperSearchTool
- Calls the **Serper Dev API** (`https://google.serper.dev/search`)
- Returns top 5 real web results for any travel query
- Used by: Destination Researcher, Budget Planner, Itinerary Designer

### 2. CalculatorTool
- Custom Python function using `eval()` with strict input validation
- Only allows: `0-9`, `+`, `-`, `*`, `/`, `(`, `)`, `.`
- Used by: Budget Planner, Validation Agent

---

## Project Structure

```
ai_travel_planner/
├── .env                          # API keys (not committed)
├── .gitignore
├── pyproject.toml
├── README.md
├── docs/
│   ├── example_output.md         # Sample travel plan output
│   └── analysis.md               # Mandatory analysis section
├── output/
│   └── execution.log             # Execution logs
└── src/
    └── ai_travel_planner/
        ├── __init__.py
        ├── main.py               # Entry point — user input & execution
        ├── crew.py               # Agent & task assembly
        ├── config/
        │   ├── agents.yaml       # Agent definitions
        │   └── tasks.yaml        # Task definitions
        └── tools/
            └── custom_tool.py    # SerperSearchTool & CalculatorTool
```

---

## Prerequisites

- Python 3.10 or higher
- [uv](https://docs.astral.sh/uv/) package manager
- Groq API key — [console.groq.com](https://console.groq.com)
- Serper Dev API key — [serper.dev](https://serper.dev)

---

## Installation

**1. Clone the repository:**
```bash
git clone https://github.com/Ali-ahsan35/Ai_Travel_Planner_A10
cd Ai_Travel_Planner_A10
```

**2. Install uv (if not already installed):**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**3. Install dependencies:**
```bash
crewai install
```

This installs all dependencies from `pyproject.toml` automatically.

---

## Configuration

**1. Create `.env` file in the project root:**
```bash
cp .env.example .env
```

**2. Add your API keys to `.env`:**
```env
GROQ_API_KEY=your_groq_api_key_here
SERPER_API_KEY=your_serper_api_key_here
```

**Getting API Keys:**

| API | Steps |
|-----|-------|
| Groq | Go to [console.groq.com](https://console.groq.com) → API Keys → Create Key |
| Serper | Go to [serper.dev](https://serper.dev) → Dashboard → API Key |


---

## Running the Project

```bash
crewai run
```

You will be prompted to enter:
```
Enter your destination: Paris
Enter travel dates (e.g. Jan 10 to Jan 15 2025): Mar 10 to Mar 15 2026
Enter your total budget (e.g. $1000): $2000
Enter your preferences (optional, press Enter to skip): beach, local food
```

The system will run all 4 agents sequentially. This takes **2-4 minutes** depending on API response times.

**Output files:**
| File | Description |
|------|-------------|
| `output/travel_plan.md` | Complete travel plan in Markdown |
| `output/execution.log` | Full execution log with agent activity |

---

## Example Output

See [`docs/example_output.md`](docs/example_output.md) for a complete sample output.

**Sample input used:**
```
Destination  : Paris
Travel Dates : Mar 10 to Mar 15 2026
Budget       : $2000
Preferences  : local food, museums
```

---

## Analysis

### Why Multi-Agent?

A single agent handling research, budgeting, itinerary, and validation would produce lower quality output. Each agent is specialized — the researcher focuses only on finding information, the budget planner focuses only on costs, and so on. This separation of concerns produces more accurate and detailed results.

### What if Serper Returns Incorrect Data?

The Validation Agent cross-checks the budget and itinerary for consistency. If Serper returns wrong prices, the budget may be inaccurate — but the structure will still be valid. To mitigate this, the budget agent searches multiple queries to cross-reference prices.

### What if Budget is Unrealistic?

The Budget Planner agent explicitly checks if the total exceeds the given budget and flags it as "Over budget" in the validation summary. The agent is instructed to stay within 10% of the given budget.

### Hallucination Risks?

The Destination Researcher is instructed to **never make up information** and always use search results. The Budget Planner uses the Calculator tool to verify all numbers. However, LLMs can still hallucinate specific restaurant names or entrance fees — these should be verified before travel.

### Token Usage?

Each run uses approximately **8,000–12,000 tokens** on Groq's free tier (100,000 tokens/day). This allows **8–12 runs per day**. Token usage is controlled via `max_iter` limits on each agent and `max_rpm=4` on the crew.

### Scalability?

The system can be extended by:
- Adding more agents (e.g., Weather Agent, Visa Requirements Agent)
- Switching to a paid LLM for higher token limits
- Adding a web interface using Streamlit or FastAPI
- Supporting multiple destinations in one trip