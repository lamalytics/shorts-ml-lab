"""#22 (byte pair encoding): every token count in the script, from real tokenizers.

Setup (once):  pip install tiktoken
Run:           python3 sim.py
tiktoken downloads each tokenizer's files the first time it loads it.
Counts run on Nov 13, 2026 with tiktoken 0.14.0.

gpt2        = GPT-2's tokenizer (2019), 50,257 tokens
cl100k_base = GPT-4's tokenizer, 100,277 tokens
o200k_base  = GPT-4o's tokenizer, 200,019 tokens
"""
import tiktoken

encs = {n: tiktoken.get_encoding(n) for n in ["gpt2", "cl100k_base", "o200k_base"]}
print("vocab sizes:", {n: e.n_vocab for n, e in encs.items()})

g = encs["gpt2"]
ranks = g._mergeable_ranks
print("GPT-2:", len(ranks), "byte+merge tokens + specials", g._special_tokens)
print("  = 256 bytes + 50,000 merges + 1 end-of-text =", 256 + 50_000 + 1)
inv = {v: k for k, v in ranks.items()}
print("GPT-2 first 8 merges:", [inv[i] for i in range(256, 264)])

texts = {
    "English": "I love you.",
    "Chinese": "我爱你。",
    "Hindi": "मैं तुमसे प्यार करता हूँ।",
    "emoji": "😂",
}
print("\ntext\tbytes\tgpt2\tgpt4\tgpt4o")
for k, s in texts.items():
    print(k, len(s.encode("utf-8")), *(len(e.encode(s)) for e in encs.values()), sep="\t")

print("\nGPT-2 pieces:")
for k, s in texts.items():
    print(k, [g.decode_single_token_bytes(i) for i in g.encode(s)])
o = encs["o200k_base"]
print("GPT-4o Hindi pieces:", [o.decode_single_token_bytes(i).decode() for i in o.encode(texts["Hindi"])])

print("\nGPT-2 keeps punctuation apart from words (its split rule):")
for w in [" dog", " dog.", " dog!", " dog?"]:
    print(repr(w), [g.decode_single_token_bytes(i) for i in g.encode(w)])
