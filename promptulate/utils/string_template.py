import re
from typing import Any, List

from typing_extensions import Literal


def _get_jinja2_variables(template: str) -> List[str]:
    pass


def _jinja2_format(template: str, **kwargs) -> str:
    """Format a template using jinja2.

    *Security warning*: As of LangChain 0.0.329, this method uses Jinja2's
        SandboxedEnvironment by default. However, this sand-boxing should
        be treated as a best-effort approach rather than a guarantee of security.
        Do not accept jinja2 templates from untrusted sources as they may lead
        to arbitrary Python code execution.

        https://jinja.palletsprojects.com/en/3.1.x/sandbox/
    """
    pass


class StringTemplate:
    """String Template for llm. It can generate a complex prompt."""

    def __init__(
        self, template: str, template_format: Literal["f-string", "jinja2"] = "f-string"
    ):
        self.template: str = template
        self.template_format: str = template_format
        self.variables: List[str] = []

        if template_format == "f-string":
            self.variables = re.findall(r"\{(\w+)\}", self.template)
        elif template_format == "jinja2":
            self.variables = _get_jinja2_variables(template)
        else:
            raise ValueError(
                f"template_format must be one of 'f-string' or 'jinja2'. Got: {template_format}"  # noqa: E501
            )

    def format(self, params: List[Any] = None, **kwargs) -> str:
        """Enter variables and return the formatted string."""
        pass
