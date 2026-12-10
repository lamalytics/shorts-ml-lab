# Long chats cost more than they look (#45)

![poster](../../media/posters/45.png)

**The video's claim:** a chat model keeps no memory between messages. Each message sends the whole chat again, so message 50 rereads 49 earlier messages. One 50-message chat costs about $3 of input; five 10-message chats cost about 70 cents. In a 54,000-token window, the model can see about 108 messages of 500 tokens.

**What the code does:** it counts tokens sent per message and sums the input cost at $5 per million input tokens, before any caching discount.

```bash
python3 long_chat_cost.py
```

```
message 50 reads 25,000 tokens
messages read by message 50: 1,275
one 50-message chat: $3.19 of input
five chats of 10: $0.69 of input
messages that fit in a 54,000-token window: about 108
```

**What it teaches:** input tokens grow with the square of the chat's length (1 + 2 + ... + n). Splitting a long chat, with a summary carried over, cuts the reread cost.

Rough math: an example of 500 tokens per message, input only, no caching. Check prices on the provider's own page.
