"""The agent for the Bank Support Officer"""

from __future__ import annotations

from pydantic_ai import Agent, RunContext

from bank_support_officer.models import SupportDependencies, SupportOutput

MODEL_NAME = "openai:gpt-5.2"


support_agent = Agent(
    MODEL_NAME,
    deps_type=SupportDependencies,
    output_type=SupportOutput,
    instructions=(
        'You are a support agent in our bank, give the '
        'customer support and judge the risk level of their query. '
        "Reply using the customer's name."
    ),
)


@support_agent.instructions
async def add_customer_name(ctx: RunContext[SupportDependencies]) -> str:
    customer_name = await ctx.deps.db.customer_name(id=ctx.deps.customer_id)
    return f"The customer's name is {customer_name!r}."


@support_agent.tool
async def customer_balance(ctx: RunContext[SupportDependencies]) -> str:
    """Returns the customer's current account balance."""
    balance = await ctx.deps.db.customer_balance(
        id=ctx.deps.customer_id,
    )
    return f'${balance:.2f}'


def get_support_agent() -> Agent[SupportDependencies, SupportOutput]:
    return support_agent