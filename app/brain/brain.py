from app.brain.loader import ModelLoader
from app.brain.prompt import PromptBuilder
from app.brain.history import History


class Brain:
    """
    Central controller of Vennela.

    Responsibilities:
    - Coordinate all brain components
    - Generate responses
    - Maintain conversation history
    """

    def __init__(self, model_path):

        self.loader = ModelLoader()
        self.loader.load(model_path)

        self.model = self.loader.get_model()

        self.history = History()

        self.prompt_builder = PromptBuilder()

    def think(self, user_message):

        messages = self.prompt_builder.build(
            self.history,
            user_message
        )
        print("messages:",messages)
        output = self.model.create_chat_completion(
            messages=messages,
            temperature=0.7,
            top_p=0.9,
            max_tokens=512
        )

        reply = output["choices"][0]["message"]["content"].strip()
        reply=reply.split(">")[2]
        self.history.add_user(user_message)
        self.history.add_assistant(reply)

        return reply

    def clear_history(self):
        self.history.clear()