from promptulate.agents.tool_agent.agent import ActionResponse, ToolAgent
from promptulate.beta.agents.assistant_agent.prompt import (
    PLAN_SYSTEM_PROMPT_TMP,
    REVIEW_SYSTEM_PROMPT_TMP,
)
from promptulate.beta.agents.assistant_agent.schema import (
    AgentPlanResponse,
    AgentReviseResponse,
    Plan,
    plan_examples,
)
from promptulate.llms.base import BaseLLM
from promptulate.output_formatter import OutputFormatter


def plan(llm: BaseLLM, user_target: str) -> Plan:
    """Generate a plan for the user target."""
    pass


def execute(tool_agent: ToolAgent, user_target: str) -> ActionResponse:
    """Execute the plan for the user target."""
    pass


def revise(llm: BaseLLM, user_target: str, original_plan: str, past_steps: str) -> Plan:
    pass
