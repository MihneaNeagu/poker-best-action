# Poker Advisor Benchmark

A challenging AI agent benchmark task built on the [Terminal Bench 2.0](https://harborframework.com) framework. This project evaluates an AI agent's ability to debug a Python poker hand advisor by identifying and fixing subtle logical bugs.

## Overview

The benchmark presents an AI agent with a broken poker advisor script that incorrectly recommends betting actions due to a subtle bug in the pot odds calculation formula. The agent must analyze the code, identify the issue, and fix it so the advisor correctly outputs the optimal action (fold, call, or raise) given a poker hand scenario.

## Task Structure

```
poker-best-action/
├── environment/          # The Docker environment the agent works in
│   ├── poker_advisor.py  # Buggy poker advisor script
│   ├── hand.json         # Input hand scenario
│   └── Dockerfile        # Container setup
├── solution/             # Ground truth solution
│   └── solve.sh          # Fix script
├── tests/                # Pytest verification logic
│   └── test_outputs.py   # Functional tests
├── instruction.md        # Prompt given to the AI agent
└── task.toml             # Task configuration
```

## The Bug

The poker advisor contains a subtle mathematical error in the pot odds formula:

```python
# Buggy version
pot_odds = bet_to_call / (pot_size + pot_size)

# Correct version
pot_odds = bet_to_call / (pot_size + bet_to_call)
```

This causes the script to miscalculate pot odds, leading to incorrect betting recommendations even when holding a strong hand.

## Difficulty

Benchmarked against **moonshotai/kimi-k2-instruct-0905** via Groq:

| Metric | Value |
|--------|-------|
| Trials | 10 |
| Mean Score | 0.50 |
| Success Rate | 50% |

A score of 0.5 means the task is genuinely challenging — the agent successfully debugs the script in roughly half of attempts, requiring real reasoning rather than simple file inspection.

## How It Works

1. The agent receives  describing the goal
2. It has access to the broken  and  in a Docker container
3. It must run the script, observe incorrect output, identify the bug, and fix it
4. Tests verify the fixed script outputs the correct action () to 

## Running Locally

### Prerequisites
- Docker
- [Harbor CLI](https://harborframework.com/docs/)
- Groq API key

### Setup

```bash
# Install Harbor
uv tool install harbor

# Set your Groq API key
export GROQ_API_KEY=your_key_here
```

### Run Oracle (verifies solution)

```bash
harbor run -p ./poker-best-action -a oracle
```

### Run AI Agent

```bash
harbor run -p ./poker-best-action -a terminus-2 --model groq/moonshotai/kimi-k2-instruct-0905 -k 10 -n 10
```

## Poker Logic

The advisor evaluates:
- **Hand strength** — ranked from high card (0) to royal flush (9)
- **Pot odds** — ratio of bet to call vs total pot
- **Table position** — early (0.7x), middle (1.0x), late (1.5x)

A combined score determines the action:
-  → raise
-  → call  
- otherwise → fold

## Tech Stack

- Python 3.12
- Docker
- Terminal Bench 2.0 / Harbor CLI
- pytest
