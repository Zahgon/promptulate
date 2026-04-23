from promptulate.hook import Hook, HookTable
from promptulate.utils.color_print import print_text


class StdOutHook:
    @staticmethod
    def handle_agent_start(*args, **kwargs):
        pass

    @staticmethod
    def handle_agent_plan(*args, **kwargs):
        pass

    @staticmethod
    def handle_agent_revise_plan(*args, **kwargs):
        pass

    @staticmethod
    def handle_agent_action(*args, **kwargs):
        pass

    @staticmethod
    def handle_agent_observation(*args, **kwargs):
        pass

    @staticmethod
    def handle_agent_result(*args, **kwargs):
        pass

    @staticmethod
    def registry_stdout_hooks():
        """Registry and enable stdout hooks. StdoutHook can print colorful
        information."""
        pass

    @staticmethod
    def unregister_stdout_hooks():
        pass
