"""Command-line interface for Bank Support Officer."""

from __future__ import annotations

import sqlite3
import sys

from bank_support_officer.agent import get_support_agent
from bank_support_officer.models import DatabaseConn, SupportDependencies, SupportOutput

MODEL_NAME = "openai:gpt-5.2"


def main(argv: list[str] | None = None) -> int:
    """Run the command-line interface."""
    prompt = _get_prompt(argv)
    if not prompt:
        example = "I have lost my credit card."
        raise SystemExit(f'Usage: python -m bank_support_officer "{example}"')
    
    with sqlite3.connect(":memory:") as conn:
        cur = conn.cursor()
        table_definition = "(id INTEGER PRIMARY KEY, name TEXT, balance REAL)"
        cur.execute(f"CREATE TABLE customers {table_definition}")
        cur.execute("INSERT INTO customers VALUES (?, ?, ?)", (123, "John", 123.45))
        conn.commit()

        deps = SupportDependencies(
            customer_id=123, 
            db=DatabaseConn(sqlite_conn=conn)
        )

        support_agent = get_support_agent()

        result = support_agent.run_sync(prompt, deps=deps)
        output = result.output

        if not isinstance(output, SupportOutput):
            print("Unknown output.")
            print(output)
            return 1

        if output.block_card:
            print("!!!! Block the card !!!!")
            print(output.support_advice)
            return 0

        print(output.support_advice)
        return 0


def _get_prompt(argv: list[str] | None = None) -> str:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        return ""

    return args[0]


