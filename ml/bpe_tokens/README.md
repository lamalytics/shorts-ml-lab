# Byte pair encoding (#22)

![poster](../../media/posters/22.png)

**The video's claim:** "I love you." is 4 tokens in English for GPT-2's tokenizer. The same sentence in Hindi is 40.

**What the code does:** it loads three real tokenizers with `tiktoken` (GPT-2, GPT-4's cl100k_base, GPT-4o's o200k_base), prints their vocabulary sizes and first merges, and counts tokens for the same sentence in English, Chinese and Hindi.

```bash
pip install tiktoken
python3 sim.py
```

```
text     bytes  gpt2  gpt4  gpt4o
English  11     4     4     4
Chinese  12     8     5     4
Hindi    67     40    26    7
```

**What it teaches:** BPE starts from 256 bytes and glues the most common pair, 50,000 times. Text the training data had little of stays in small pieces, so it costs more tokens. Newer tokenizers with bigger vocabularies close most of the gap (40 to 7 for Hindi).

`tiktoken` downloads each tokenizer's files the first time it loads it.
