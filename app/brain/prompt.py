from app.core.config import Config


class PromptBuilder:
    """
    Builds prompts for the language model.

    Responsibilities:
    - Build system prompt
    - Append conversation history
    - Append current user message
    """

    def __init__(self):

        self.config = Config()

    def build(self, history, user_message):

        messages = []

        messages.append(self._system_message())

        messages.extend(history.get_messages())

        messages.append({
            "role": "user",
            "content": user_message
        })

        return messages

    def _system_message(self):

        personality = self.config.personality
        owner = self.config.owner

        rules = "\n".join(
            f"- {rule}"
            for rule in personality["system_rules"]
        )

        content = f"""
You are {personality['name']}.

Version:
{personality['version']}

Creator:
{personality['creator']}

Role:
{personality['role']}

Description:
{personality['description']}

Personality:
{personality['personality']}

Your owner is {owner['name']}.

Always communicate in {personality['language']}.

Offline Mode:
{personality['offline']}

Rules:
{rules}
"""

        return {
            "role": "system",
            "content": content.strip()
        }