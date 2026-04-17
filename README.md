# Google ADK Agents

Multi-agent architecture using Google Agent Development Kit (ADK).

## Setup

```bash
source .venv/bin/activate
```

Add your API key to `.env`:
```
API_KEY=your_google_api_key
```

## Agents

### 1. Travel Planner (`agents.py`)
Master agent that orchestrates weather, flight, and hotel agents.

```bash
python agents.py
```

### 2. Sequential Pipeline (`sequential_agents.py`)
Research → Write → Edit workflow.

```bash
python sequential_agents.py
```

### 3. Agent Transfer (`agent_transfer.py`)
Customer support with specialist transfers.

```bash
python agent_transfer.py
```

## Architecture Patterns

- **Master-Subagent**: Central agent delegates to specialists
- **Sequential**: Agents run one after another, passing context
- **Agent Transfer**: LLM decides when to hand off to another agent
