from app.api import AssistantApp


def main() -> None:
    app = AssistantApp()
    session = app.create_session("local-user")

    print("Vennela is ready. Type 'exit' to quit.")
    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == "exit":
            break
        response = app.send_message(session["id"], user_input)
        print(f"Assistant: {response}")


if __name__ == "__main__":
    main()
