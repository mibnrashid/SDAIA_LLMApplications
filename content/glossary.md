# Glossary

One line per term: `Term | plain meaning | slide`. The slide is the title of the slide, so that a new order breaks nothing. A number also works. `tools/build_resources.py` puts these on the resources page.

## Day 1

LLM application | Normal software in which one or a few steps are done by an LLM. The rest is code you already know. | LLM application
Generative AI | AI that makes new text, pictures or sound. | AI, machine learning and generative AI
LLM (large language model) | A model trained on a very large amount of text to predict the next token. | Large language model (LLM)
Next-token prediction | The one thing an LLM does: it gives every possible next token a score, one is picked, and it starts again. | Next-token prediction
Token | A piece of text that the model reads and writes: a word, a part of a word, or a sign. Prices and limits are counted in tokens. | Tokens
Tokenizer | The program that cuts a text into tokens. | Tokens
Byte pair encoding (BPE) | A way to build the list of tokens: join the pair that stands together most often, again and again. | Byte pair encoding (BPE)
Transformer | The kind of network inside today's LLMs. | The transformer
Attention | The step in which each token collects information from itself and the tokens before it. | Attention
Parameters (weights) | The numbers inside the model that training sets. | Pre-training and parameters
Pre-training | The first and longest part of training: predict the next token of real texts. | Pre-training and parameters
Instruction tuning | Training on instructions with good answers, so that the model answers and does not only continue the text. | Instruction tuning and human preferences
Softmax | The calculation that turns scores into probabilities. | Softmax: from scores to probabilities
Temperature | A setting that divides the scores before softmax. Low: nearly the same answer each time. High: more variety. Some models ignore it. | Temperature
Top-k and top-p | Settings that allow only the best tokens to be picked. | Top-k and top-p
Knowledge cutoff | The date where the training data ends. The model has read nothing newer. | Knowledge cutoff
Hallucination | A statement that sounds right and is false. It is made in the same way as a right one. | Hallucination
Context window | All the text the model can see in one request, with its own answer. It has a maximum size in tokens. | Context window
API | The address and the rules that your program uses to ask another program for something. | API: request and response
API key | A password that tells the provider who is calling and who pays. It goes in Colab Secrets, never in a notebook. | API keys
System message | The part of a request where you, the developer, say what the application is and how it must behave. | System, user and assistant messages
Finish reason | The field that says why the model stopped: finished, cut by the limit, or asking for a tool. | Finish reason
Stateless | The model keeps nothing between two calls. | Stateless calls
Conversation history | The list of messages in your program. You send the whole list with each request. | Conversation history
Rate limit | The most requests or tokens you may use in a period of time. Over it, you get error 429. | Rate limits
Exponential backoff | Waiting longer after each failed try, for example 2, 4, 8 seconds. | Retries and exponential backoff
Prompt engineering | Writing and testing the instructions of an application, so that they work for messages you have never seen. | Prompts and prompt engineering
Zero-shot | A prompt with a task and no solved examples. | Zero-shot prompting
Few-shot | A prompt with a few solved examples. | Few-shot prompting
Role prompting | One line that says who the model is or where its answer is used. It changes the tone and adds no knowledge. | Role prompting
Delimiters | Marks around a part of the prompt, such as `<message>` tags, that show where the data begins and ends. | Delimiters
Chain of thought | The model writes the steps first and the answer last. | Chain of thought
JSON | A text format with names and values that programs can read. | JSON
Schema | A form with rules: which fields, which type, which values are allowed. | Schema
Pydantic | A Python library that describes a form as a class and checks data against it. | The form as a Pydantic class
Constrained decoding | While the model writes, every token that would break the schema is crossed out. | Constrained decoding
Repair loop | Sending the model its own wrong output with the error message, at most twice. | The repair loop
Valid and correct | Valid: the reply fits the form. Correct: it says the right thing. You need to count both. | Valid and correct
Exit value | A value that lets the model say that nothing fits: `other` for a label, `null` for a field. | Exit values: other and null
Open-weight model | A model whose parameters you can download and run on your own machine. | Closed and open-weight models
Reasoning model | A model that writes hidden steps before its answer. Better on problems with several steps. You pay for the steps. | Reasoning models
Benchmark | A public test with known answers that is used to compare models. | Benchmarks and your own test

## Day 2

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
Repo (repository) | The folder of a project on GitHub, with its old versions. The README is the text on its first page. | Tonight

## Day 3

False claim of action | The model says that it did something, and no system was changed. | False claims of action
Tool | A function of your program that the model may ask for. | Tool calling (function calling)
Tool calling (function calling) | The model replies with the name of a tool and its inputs, your code runs the function, and the result goes back to the model. | The four steps of a tool call
Tool schema | What the model knows about a tool: name, description and the form of the inputs, which are called parameters. | The tool schema
Tool call | The reply in which the model asks for a tool: a name and the arguments, as text. Nothing has happened yet. | The tool call in the reply
Tool result | What the function gave back, sent to the model as one more message. | Running the tool and sending the result
Parallel tool calls | Several tool calls in one reply. | Parallel tool calls
Tool choice | A setting: the model may call a tool, must call one, or must not. | Tool choice: auto, required, none
Strict mode | The provider enforces the tool schema. Not every service does it. | The tool schema
Error message for a model | A tool result that says what was wrong and what is possible now. | Error messages for a model
Read tool and write tool | A read tool only looks. A write tool changes something outside, so a person says yes first. | Read tools and write tools
Human approval (human in the loop) | The app shows exactly what will be done, and it is done only after a clear yes. | Human approval
Idempotency | Doing it twice has the same effect as doing it once. | Idempotency: the same action twice
Workflow | Your code decides the order of the steps. The model does the language inside a step. | Workflow and agent
Prompt chaining | Fixed steps, one after the other. A gate is a check in code between two steps. | Prompt chaining
Routing | A first small step sorts the message, and each kind has its own path. | Routing
Parallelization | Several calls at the same time: different parts (sectioning) or the same question several times (voting). | Parallelization
Orchestrator-workers | One call writes the list of parts, and other calls do one part each. | Orchestrator-workers
Evaluator-optimizer | One call writes, another one checks, and the text goes back until it passes or the limit is reached. | Evaluator-optimizer
Agent | A model that uses tools in a loop and chooses the next step itself. | Agent
ReAct | The loop of an agent: reason, act, observe, and again. | The agent loop: ReAct
Stopping rule | A rule that ends the loop: finished, step limit, token limit, or a repeated call. | Stopping rules
Compounding error | A small chance of a mistake in each step becomes a large one for the whole run. | Compounding error
Trace | The record of one run: for each step the tool, the input, the result, the tokens and the time. | Traces
Planning | The model writes a list of steps first and then does them. | Planning
Reflection (self-correction) | The model checks its own result and tries again. It needs information from outside to help. | Reflection (self-correction)
Agentic RAG | Search is one of the tools, and the model decides when to use it. | Agentic RAG
MCP (Model Context Protocol) | An open standard for how AI apps ask for tools and data. | The N × M problem
Host, client, server | The app with the model, the part in it that talks to one server, and the program that offers the tools. | Host, client and server
Resource | A text or data that an MCP server offers under an address. | Tools, resources and prompts
Transport | The way the MCP messages travel: stdio on one computer, Streamable HTTP on the web. | Local and remote servers
Tool poisoning | Instructions hidden in the description of a tool. | Tool poisoning
Multi-agent system | Several agents share one task, usually each with its own window. | Multi-agent systems
Supervisor and handoff | A supervisor calls other agents like tools. In a handoff, another agent takes over the conversation. | Supervisor and handoff
Skill | A folder with instructions that is opened only when a request needs it. | Agent skills
Framework | A ready-made package for the loop, the connections and the log. | Agent frameworks

## Day 4

Evaluation | Ask the app the same questions before and after each change, check all answers in the same way, and compare the scores. | Evaluation of an LLM application
Test case | A question and what must be true of a good answer, written so that a program can check it. | Test case
Test set | All test cases together. Ours has 56 in six groups. | Test set: six kinds of cases
Check by code | A rule that a program can look at: a word, a number, a source, a tool. | Checks by code
Results by group | The score for each kind of question. The total can hide that one group got worse. | Results by group: the same total
Regression | Something that worked before the change and does not work after it. | Regression: a friendly answer
Regression test | All old test cases again, after every change. | Regression test
Error analysis | Read the failures and sort them: is it the test, the data or the app? | Error analysis
LLM as a judge | A second model call reads an answer and returns a verdict with a reason. Also called a grader. | LLM as a judge
Expected answer | The short right answer that a person wrote for a test case. The judge compares with it. | Judge with an expected answer: our test
Agreement | How often the judge and a person give the same verdict. | Agreement with people
Cohen's kappa | Agreement without the part that is luck. 1 is perfect, 0 is luck. | Agreement by chance: Cohen's kappa
False pass, false fail | The judge approves a bad answer, or it rejects a good one. | False pass and false fail
Length bias | A judge prefers the longer answer, even when it is not better. | Length bias
Position bias | A judge prefers the first or the second place, whatever stands there. | Position bias
Prompt injection | Text that somebody else wrote changes what the model does. | Prompt injection
Direct prompt injection | The user types the attack into the chat. | Direct prompt injection
Indirect prompt injection | The attack stands in a page, a mail or a file that the app reads. | Indirect prompt injection
Knowledge poisoning | False facts are planted in the documents of a RAG app. | Indirect prompt injection: a poisoned page
Jailbreak | Text that makes a model break the safety rules of its maker. | Jailbreak and prompt injection
Data leak | Private data reaches somebody who has no right to it. | Data leaks
Lethal trifecta | Text from outside, private data and a way to send data out, together in one app. | The lethal trifecta
OWASP Top 10 | A list of the most important risks of LLM applications, edition 2026. | OWASP Top 10 for LLM applications
Defence in depth | Several different checks, one behind the other. | Defence in depth
Allowlist | A list of what may come in. Everything else stays outside. | Input check: trusted sources
Input check | Code decides which texts the model may read. | Input check: trusted sources
Least privilege | Every user, program and tool gets only the rights that it needs. | Least privilege
Output check | Code reads the answer before the user does. | Output check
Approval fatigue | People who are asked all the time say yes without reading. | Human approval: show the real arguments
Dual LLM pattern | One model reads the foreign text and has no tools. Another one has the tools and never sees the text. | The dual LLM pattern
Personal data | Data that can identify a person, alone or together with other facts. | Personal data
Data minimisation | Send only what the task needs. | Personal data
Unbounded consumption | An app without limits, so one user can use up your requests or your money. | Unbounded consumption
False alarm | A defence stops an honest user. | False alarms
Latency | The time from the question to the answer. | Latency: first token and total time
Time to first token (TTFT) | The wait from the call of the model to its first token. | Latency: first token and total time
Streaming | The answer appears while the model writes it. It ends at the same time. | Streaming
Exact caching | Save an answer and return it when the same text is asked again. Never for personal or live data. | Exact caching
Semantic caching | Return a saved answer when a similar question was asked before. | Semantic caching
Cascade | A small model answers first. A big model answers only when a check fails. | Small model first: a cascade
Timeout | The longest time that your program waits for the service. | Timeouts
Jitter | A random change of each wait, so that not everybody comes back at the same moment. It can be small, or the whole wait is random. | Retries: backoff with jitter
Second provider | Another company that takes over when the first one is down. | A second provider
Deployment | The app runs on a computer where other people can use it at any time. | Deployment
Gradio | A free Python library that builds a web page around your function. | A web page with Gradio
Log | A file where the app writes one line for every request. | Logs
Monitoring | Watch numbers from the running app, and get a message when one is unusual. | Monitoring
Drift | Users slowly ask about other things than before. | Changes after the launch
Canary release | A small share of the users gets the new version first. | Changing the model safely
Rollback | Go back to the last good version. | Changing the model safely
