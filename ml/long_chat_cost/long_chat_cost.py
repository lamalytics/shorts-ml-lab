"""#45 long chats: the rough math behind the video. Run: python3 long_chat_cost.py

Example: every message (question + answer) is 500 tokens. A chat model keeps no memory between
requests, so message n sends all n messages as input. Prices are input tokens only, before caching
discounts, at $5 per 1M input tokens (the API price used in the video, checked Dec 2, 2026).
"""
TOKENS_PER_MESSAGE = 500
PRICE_PER_M = 5.00
WINDOW = 54_000  # context window of the chat model in the video, in tokens


def messages_read(n):
    """Messages the model has read by the time it answers message n: 1 + 2 + ... + n."""
    return n * (n + 1) // 2


def chat_input_cost(n):
    return messages_read(n) * TOKENS_PER_MESSAGE * PRICE_PER_M / 1_000_000


if __name__ == "__main__":
    n = 50
    print(f"message {n} reads {n * TOKENS_PER_MESSAGE:,} tokens")
    print(f"messages read by message {n}: {messages_read(n):,}")
    print(f"one {n}-message chat: ${chat_input_cost(n):.2f} of input")
    five = 5 * chat_input_cost(n // 5)
    print(f"five chats of {n // 5}: ${five:.2f} of input")
    print(f"messages that fit in a {WINDOW:,}-token window: about {WINDOW // TOKENS_PER_MESSAGE}")
