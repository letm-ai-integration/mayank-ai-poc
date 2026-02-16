
# MCP Database POC (UV)

## Setup

Install uv (if not installed):
    pip install uv

Install dependencies:
    uv sync

Run server:
    uv run python server.py

## Tools Available

- add_user(name, email)
- query_users_by_domain(domain)
- count_users()
