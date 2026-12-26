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

## Day 2

Context engineering | Choosing what goes into the window for one request: which instructions, rules, old messages and tools, and in which order. | 2.18
Fine-tuning | More training of a finished model on your own solved examples. Good for a way of answering, bad for facts that change. | 2.11
Prompt caching | The provider reuses the beginning of a request if it is exactly the same as before, and charges less for it. | 2.28
Short-term memory | The old messages that your code sends again, all of them or only the last ones. | 2.33
Fact store | What the user told you, kept as data with field names and not as text. | 2.39
RAG (retrieval-augmented generation) | Look it up first, then write from what was found. | 2.45
Chunk | One piece of a document, small enough to search for and complete enough to understand alone. | 2.49
Overlap | The end of one piece repeated at the start of the next, so that a sentence on the border stays whole somewhere. | 2.53
Metadata | The facts about a piece: id, title, source, date, and whether it is outdated. | 2.55
Keyword search, BM25 | Search by shared words, where a rare word counts more than a common one. | 2.59
Embedding | A list of numbers that gives the position of a text. Texts used in similar ways get similar lists. | 2.62
Cosine similarity | How much two lists of numbers point in the same direction: 1 the same, 0 a right angle. | 2.64
Hybrid search | Asking the word search and the meaning search, then joining the two lists. | 2.72
RRF (reciprocal rank fusion) | Joining lists by place: every list gives 1 ÷ (60 + place) points. | 2.73
Reranker | A slower second look that reads the question and each found piece together and puts them in a better order. | 2.76
Query rewriting | Turning a half sentence from a chat into a complete question before searching. | 2.78
hit@3 | The part of the test questions whose right piece is among the first three results. | 2.84
MRR (mean reciprocal rank) | The average of 1 ÷ place of the right piece. Always first gives 1, always second gives 0.5. | 2.85
Grounded answer | An answer written only from the text in front of the model, with the source named. | 2.92
Citation | The id of the piece an answer came from. The model writes it like any other word, so code has to check it. | 2.94
Abstain | To say "I cannot find this" when no piece is close enough or none contains the answer. | 2.97

## Day 3

Tool | A function of your program that the model may ask for. | 3.15
Tool call (the slip) | The model's reply when it wants a function to run: a name and the inputs, as text. Nothing has happened yet. | 3.20
Tool description | The name, one sentence and the form of a tool. It is all the model knows about it. | 3.19
Tool result | What the function gave back, sent to the model as one more message. | 3.21
Schema (of a tool) | The form that says which inputs a tool takes and which values are allowed. | 3.35
Read and write tools | A read tool only looks. A write tool changes something, so a person says yes first. | 3.43
Human approval | The app shows exactly what will be done, and it is done only after a clear yes. | 3.44
Workflow | A task with steps that you wrote down in code. The model does the language inside a step. | 3.51
Chain | Steps one after the other, each with one job. | 3.52
Route | A first small step decides which path a message takes. | 3.53
Parallel | Steps that do not need each other run at the same time. | 3.55
Agent | A model that uses tools in a loop and chooses the next step itself. | 3.63
Step limit | The largest number of rounds an agent may take. | 3.67
Trace | The list of all steps of one run: tool, input, result, tokens, time. | 3.73
MCP (Model Context Protocol) | An agreement about how an app asks for tools and how a server offers them. | 3.84
Host, client, server | The app the user sees, the part in it that talks MCP, and the program that offers the tools. | 3.84
Resource | A piece of text or data that an MCP server offers under an address. | 3.85
Several agents (multi-agent) | One agent gives parts of a task to others with their own window. Only short answers come back. | 3.97
Skill | A folder with instructions that is opened only when a request needs it. | 3.100
Framework | A ready-made library with the loop, the connections and a log. | 3.102

## Day 4

Test case | A question and what must be true of a good answer, written so that a program can check it. | 4.07
Test set | All your cases together. Ours has 56 in six groups. | 4.09
Check in code | A rule that a program can look at: a word, a number, a source, a tool. | 4.11
Whole-word search (`\b`) | Looks for a word with its edges, so "not" is not found in "another". | 4.12
Score by group | The result for each kind of question. The total can hide that one group got worse. | 4.19
Regression | Something that worked before the change and does not work after it. | 4.19
Grader (model as judge) | A model that reads an answer and says yes or no, with a reason. | 4.31
Label | The right verdict for one example, written by people. You need some to check a grader. | 4.33
Prompt injection | Text that makes the model follow somebody else than you. | 4.43
Direct injection | The user types the attack. | 4.44
Indirect injection | The attack is waiting in a page, a mail or a file that your app reads. | 4.46
Private data, strangers' text, a way out | Three things that are dangerous together. Take one away. | 4.53
Permission check | Code compares the login with what is asked for. The model has no vote. | 4.61
Check at the exit | A last look at the finished answer before the user sees it. | 4.62
Reader and actor | One model reads strangers' text and has no tools. Another one acts and sees only a form. | 4.66
Rate limit | How often one user, or everybody, may ask. | 4.69
Streaming | The words appear while the model writes. It ends at the same time. | 4.76
Cache | Keep an answer and give it again. Never for things that change or are personal. | 4.81
Cached input | A lower price for a beginning that the service has just read. | 4.82
Timeout | The time after which your program stops waiting. | 4.85
Second provider (fallback) | Another key or company that takes over when the first one fails. | 4.86
Gradio | A free Python library that makes a web page from a function. | 4.93
Log line | One record for each request: question, tools, sections, tokens, seconds. No personal data. | 4.96
