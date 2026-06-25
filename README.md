# Self-Correcting LangGraph Agent

## Overview

This project demonstrates a self‑correcting agent built with LangGraph and LangChain. The agent attempts to execute a task using an unreliable tool, verifies the result with an LLM, and retries until success or a maximum number of attempts is reached.

## Installation

```bash
# Create a virtual environment
python -m venv .venv
source .venv/bin/activate   # On Windows use .venv\\Scripts\\activate

# Install dependencies
pip install -e .
```

The project uses the OpenAI API. Set your API key:

```bash
export OPENAI_API_KEY=your_api_key_here   # On Windows use set
```

## Usage

```bash
python main.py "Calculate the sum of 2 and 3"
```

### Options

- `--max-attempts`: Maximum number of attempts (default: 3)

## Example Output

```
Task: Calculate the sum of 2 and 3
Attempts: 2
Status: success
Result: Result for task: Calculate the sum of 2 and 3
```

If the tool fails repeatedly:

```
Task: Calculate the sum of 2 and 3
Attempts: 3
Status: failed
Error: Simulated tool failure
```

## Project Structure

- `agent.py` – Defines the agent state, nodes, and graph.
- `unreliable_tool.py` – Simulates an unreliable tool.
- `main.py` – CLI entry point.
- `README.md` – Documentation.

## Extending the Agent

You can add new tools or verification strategies by adding new nodes to the graph and updating the transition logic.
