# Glossary

One line per term: `Term | plain meaning | slide`. `tools/build_resources.py` puts these on the resources page.

## Day 1

Generative AI | Software that makes new text, pictures or sound, instead of only choosing between fixed answers. | 1.12
LLM (large language model) | A model trained on a very large amount of text to do one thing: say which piece of text is likely to come next. | 1.12
LLM application | Normal software with an LLM inside one or two of its steps. The rest is code you already know. | 1.14
Token | A piece of text the model reads and writes. Often a short word or a part of a longer one. Prices and limits are counted in tokens. | 1.24
Temperature | A setting that sharpens or flattens the chances of the next token. Low: nearly the same answer each time. High: more variety. Some models ignore it. | 1.30
Cutoff date | The day the training text ends. The model knows nothing later than this unless you send it. | 1.33
Hallucination | An invented answer that sounds as sure as a right one. It is made in the same way, because nothing checks the truth. | 1.35
Context window | Everything the model can see for one reply: instructions, messages, documents and its own answer. It has a maximum size in tokens. | 1.37
Open model | A model you can download and run on your own computer or server. | 1.42
API | The address and the rules your program uses to ask another program for something. Here: send messages, receive a reply. | 1.42
Reasoning model | A model that writes hidden notes before its answer. Better on problems with several steps. The notes cost time and money. | 1.45
System message | The part of a request where you, the developer, say what the application is and how it must behave. | 1.58
Rate limit | How many requests or tokens you may use in a minute or a day. Over it, you get error 429. | 1.64
API key | A password that tells the provider who is calling and who pays. It goes in Colab Secrets, never in a notebook. | 1.67
Prompt | The text you send: the task, the rules, the examples and the data. Treat it like code, with versions and tests. | 1.78
Few-shot | Putting a few solved examples in the prompt, so that the model copies the pattern. | 1.76
JSON | A text format with names and values that programs can read. | 1.95
Schema | A form with rules: which fields, which type, which values are allowed. | 1.98
Pydantic | A Python library that describes a form as a class and checks data against it. | 1.100
Repair | Sending the model its own wrong output with the error message, so that it can correct it. At most twice. | 1.105
Valid rate, correct rate | Valid: the share of replies that fit the form. Correct: the share that say the right thing. You need both. | 1.109
