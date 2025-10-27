from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer, ListTrainer

def main():
    # Create a new chatbot
    bot = ChatBot(
        'Assistant',
        storage_adapter='chatterbot.storage.SQLStorageAdapter',
        logic_adapters=[
            'chatterbot.logic.BestMatch',
            'chatterbot.logic.TimeLogicAdapter'
        ],
        database_uri='sqlite:///database.sqlite3'
    )

    # Train with full English corpus
    corpus_trainer = ChatterBotCorpusTrainer(bot)
    corpus_trainer.train('chatterbot.corpus.english')

    # Train with custom Q&A
    custom_trainer = ListTrainer(bot)
    custom_trainer.train([
        "Do you like hats?",
        "Yes, I like hats. Do you like hats?",
        "I like hats too.",
        "Great! What's your favorite style?",
        "What's your favorite color?",
        "I like blue. How about you?",
        "I like red."
    ])

    print("Bot is ready to chat! Type 'exit', 'quit', or 'bye' to stop.\n")

    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue  # skip empty input

            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("Assistant: Goodbye! 👋")
                break

            bot_response = bot.get_response(user_input)
            print(f"Assistant: {bot_response}")

        except (KeyboardInterrupt, EOFError):
            print("\nAssistant: Goodbye! 👋")
            break

if __name__ == "__main__":
    main()
