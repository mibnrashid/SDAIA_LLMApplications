# Glossary

One line per term: `Term | plain meaning | slide`. The slide is the title of the slide, so that a new order breaks nothing. A number also works. `tools/build_resources.py` puts these on the resources page.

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

Stateless | The model keeps nothing after a call. Your code sends the old messages again. | Stateless model
Sliding window memory | Only the last few turns are sent. Older turns are lost for the model. | Sliding window memory
Summary memory | A model turns the old turns into a short text, and the text is sent in their place. | Summary memory
Structured memory | Chosen facts about the user, kept in named fields outside the conversation. | Structured memory
Short-term and long-term memory | Short-term: this conversation. Long-term: a database that keeps facts from one conversation to the next. | Short-term and long-term memory
Context engineering | Choosing, for each request, which text goes into the context window: instructions, rules, old messages, facts. | Context engineering
Lost in the middle | Models often use information at the start or the end of a long context better than information in the middle. | Lost in the middle
Context rot | The longer the context gets, the less reliably the model uses it. | Context rot
Prompt caching | The provider reuses the beginning of a request if it is exactly the same as before, and charges less for it. | Prompt caching
Parametric knowledge | What a model learned in training. It is stored in its weights, and it has no source. | Knowledge inside the weights
Fine-tuning | Training an existing model further on your own examples. Good for behaviour, bad for facts that change. | Fine-tuning
RAG (retrieval-augmented generation) | The program first looks up text that fits the question, and the model then writes the answer from this text. | Retrieval-augmented generation (RAG)
Indexing phase and query phase | Indexing prepares the documents once: clean, cut, embed, store. The query phase runs for every question. | The RAG pipeline: indexing phase and query phase
Parsing | Turning a file into plain text and keeping its structure, such as headings and tables. | Parsing and cleaning documents
Chunk | A part of a document that is stored, found and sent to the model as one unit. | Chunk
Chunk overlap | The end of one chunk is repeated at the start of the next. | Fixed-size chunking and chunk overlap
Recursive chunking | Cutting at the biggest border that fits: paragraph, line, then space. | Recursive chunking
Semantic chunking | Cutting where the meaning changes, between two neighbouring sentences that are not similar. | Semantic chunking
Parent-child chunks | Search in small chunks, and send the model the bigger chunk around them. | Parent-child chunks
Metadata | Facts about a chunk, stored beside its text: id, title, source, date. | Metadata
Retrieval and top-k | Retrieval finds the chunks that fit a question best. Top-k keeps the k best ones. | Retrieval and top-k
Inverted index | A table that gives, for each word, the list of documents that contain it. | Inverted index
TF-IDF | A score for a word: how often it stands in the chunk, times how rare it is in all chunks. | TF-IDF: rare words count more
BM25 | The usual formula of keyword search. Rare words count more, repeated words help less and less, long texts get less for each word. | BM25
Embedding | A list of numbers (a vector) that a model calculates for a text. Texts with a similar meaning get vectors that are near each other. | Embeddings
Cosine similarity | A measure for the angle between two vectors: 1 for the same direction, 0 for a right angle. | Cosine similarity
Hybrid search | The same question goes to a keyword search and to a semantic search, and the two lists are joined. | Hybrid search
RRF (reciprocal rank fusion) | Joining lists by place: in every list a chunk gets 1 ÷ (60 + place) points. | Reciprocal rank fusion (RRF)
Re-ranking | A second, slower step. A model reads the question together with each found chunk and puts the chunks in a better order. | Re-ranking
Query rewriting | Changing the user's message into a complete question before the search. | Query rewriting
HyDE | Searching with an invented answer, because a rule looks more like another rule than like a question. | Hypothetical document embeddings (HyDE)
Vector database | A database that stores each chunk with its vector and its metadata, and finds the nearest vectors fast. | Vector database
ANN (approximate nearest neighbour search) | Comparing the question with only a few vectors. Much faster, and it can sometimes miss one. | Approximate nearest neighbours: the idea of HNSW
Golden question set | Realistic questions with the ids of the right chunks, checked by a person. | Golden question set
hit@k | Is at least one right chunk among the first k? | Hit rate: hit@k
Precision@k and recall@k | Precision: how much of what we send is right. Recall: how much of what we need was found. | Precision@k and recall@k
MRR (mean reciprocal rank) | The average of 1 ÷ place of the first right chunk. | Mean reciprocal rank (MRR)
Grounded answer | An answer in which everything comes from the text that was sent with the question. | Grounding
Citation | The id of the chunk that supports a statement. The model writes it like any other text, so code has to check it. | Citations
Refusal threshold | The lowest score at which the app still tries to answer. Under it, the app says "I cannot find this". | Refusal threshold
Faithfulness | The share of the statements in an answer that the chunks support. | Evaluating the answer: faithfulness and relevance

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
