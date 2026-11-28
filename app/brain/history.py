class History:
    """
    Stores the current conversation between the user and Vennela.

    Responsibilities:
    - Store conversation messages
    - Return conversation history
    - Clear conversation
    """

    def __init__(self):
        self.messages = []

    def add(self, role, content):
        """
        Adds a message to the conversation.
        """

        self.messages.append({
            "role": role,
            "content": content
        })

    def add_user(self, content):
        self.add("user", content)

    def add_assistant(self, content):
        self.add("assistant", content)

    def get_messages(self):
        return self.messages.copy()

    def clear(self):
        self.messages.clear()

    def __len__(self):
        return len(self.messages)