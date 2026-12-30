"""build_project_nb.py: writes project/starter.ipynb and project/example/project.ipynb from one list of cells.

    python tools/build_project_nb.py           build both (the saved outputs of the example are kept if no cell changed)
    python tools/build_project_nb.py --run     run the example once on the paid key and save its outputs and its documents

The starter is never run and has no outputs. Both notebooks have the same cells in the same order:
both(...) is the same in both, fill(starter, example) is the part that a team writes itself.
"""
import os
import re
import sys
import tempfile
import time

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, 'tools'), os.path.join(ROOT, 'labs')]
from nb.common import RAW, REPO  # noqa: E402

COLAB = f'https://colab.research.google.com/github/{REPO}/blob/main/project'
SITE = 'https://mibnrashid.github.io/SDAIA_LLMApplications'
STARTER = os.path.join(ROOT, 'project', 'starter.ipynb')
EXAMPLE = os.path.join(ROOT, 'project', 'example', 'project.ipynb')
CELLS = []


def fill(kind, starter, example):
    CELLS.append((kind, starter.strip('\n'), example.strip('\n')))


def both(kind, src):
    fill(kind, src, src)


# ------------------------------------------------------------------------------------------------ setup
fill('md', f'''# Project starter · Build your agent

**Building Applications on Large Language Models** · Musa Ibn Rashid, SDAIA Academy

This notebook is a small agent for a lost and found desk. **Change it into your own agent,** one step after the other. The parts that you write are marked **TODO**. The other cells can stay as they are.

1. **File → Save a copy in Drive.** Without a copy, your work is lost when you close the page.
2. Run the cells from top to bottom once, and read what each one prints.
3. Then start with Step 1 and put in your own use case.

[The project page]({SITE}/project/) · [A finished example]({COLAB}/example/project.ipynb)

## Setup

This cell installs the library, connects the model with your key `GEMINI_API_KEY` from Colab Secrets, and loads `cosine` from Lab 2A. You do not need to change it.''',
     f'''# The desk agent of Olive House

An example project for the course **Building Applications on Large Language Models**, SDAIA Academy. It is the [project starter]({COLAB}/starter.ipynb), filled in.

The building, the handbook, the repair list and the messages are invented. The answers are real: they come from the run that is saved in this notebook.

## Setup

This cell installs the library, connects the model with the key `GEMINI_API_KEY` from Colab Secrets, and loads `cosine` from Lab 2A.''')
both('code', f'''PROVIDER = "google"  # @param ["google", "gemma", "groq", "claude", "local"]
!pip -q install openai pydantic
!wget -q -nc {RAW}/labs/llm.py
from llm import LLM, strict_schema
llm = LLM(PROVIDER)

import json, math, os
from pydantic import BaseModel, Field, ValidationError

# From Lab 2A: how close are two vectors? A higher number means a closer meaning
def multiply_and_add(first, second):
    total = 0
    for first_number, second_number in zip(first, second):
        total = total + first_number * second_number
    return total

def cosine(first, second):
    first_length = math.sqrt(multiply_and_add(first, first))
    second_length = math.sqrt(multiply_and_add(second, second))
    return multiply_and_add(first, second) / (first_length * second_length)

print("All set")''')

# ------------------------------------------------------------------------------------------------ 1
fill('md', '''## Step 1 · Use case

**TODO:** double-click this cell and write about your own agent.

**Who uses it:** the visitors of a sports hall who lost something.

**What it does for them:** it tells them if their thing was found, and how they get it back. Today one person at the desk answers every message.

**Its steps:**

1. A visitor writes a message.
2. The agent decides what it needs: the desk rules, the list of found things, or both.
3. It searches the rules, or it looks in the list.
4. It answers in one or two sentences and names the rule it used.
5. If a person at the desk has to help, it says so.''',
     '''## Step 1 · Use case

**Who uses it:** the tenants of Olive House, an apartment building with 40 flats and one person at the desk.

**What it does for them:** it answers questions about the house rules, and it tells them when their repair will be done. Today the person at the desk looks up every answer, and a water leak can wait behind ten questions about parking.

**Its steps:**

1. A tenant writes a message, in English or Arabic.
2. The agent decides what it needs: the house handbook, the repair list, or both.
3. It searches the handbook, or it looks up the repairs of the flat.
4. It answers in one or two sentences and names the parts of the handbook it used.
5. If a person at the desk has to act, it says so.''')

# ------------------------------------------------------------------------------------------------ 2
fill('md', '''## Step 2 · Define the agent

**The model** is the one from the setup cell. **The system prompt** tells it how to work. It has the six parts from Day 1. Keep the six names and write your own text under each one.''',
     '''## Step 2 · Define the agent

**The model** is the one from the setup cell. **The system prompt** tells it how to work. It has the six parts from Day 1.''')
fill('code', '''# TODO: your own text under each of the six names
SYSTEM_PROMPT = """
# Role
You are the assistant of the lost and found desk of a sports hall.

# Task
Answer the message of a visitor.

# Context
Visitors write in a hurry, in English or Arabic. They cannot see our list of found things.

# Rules
Rules of the desk come from search_documents. Found things come from find_thing.
Never answer from memory. If the tools do not give the answer, say that you do not know.

# Format
answer: at most two short sentences, in the language of the message.
sources: the ids of the chunks you used. An empty list if you used none.
needs_person: true for theft, a complaint, or when you do not know the answer.

# Examples
Message: Somebody took my jacket out of my locker!
answer: I am sorry. This looks like theft, so a person at the desk will help you.
sources: []
needs_person: true
"""

print("Model:", llm.model)
print("The system prompt has", len(SYSTEM_PROMPT.split()), "words")''',
     '''SYSTEM_PROMPT = """
# Role
You are the assistant of the desk of Olive House, an apartment building.

# Task
Answer the message of a tenant.

# Context
Tenants write in a hurry, in English or Arabic. There is one person at the desk.
A water leak, a smell of gas and a person stuck in the lift are emergencies.

# Rules
House rules, prices and repair times come from search_documents. The repairs of one flat come from repair_status.
Never answer from memory. If the tools do not give the answer, say that you do not know.
In an emergency, first say what the tenant has to do now.

# Format
answer: at most two short sentences, in the language of the message.
sources: the ids of the chunks you used. An empty list if you used none.
needs_person: true for an emergency, a complaint, or when you do not know the answer.

# Examples
Message: The man in flat 21 shouts at my children every day.
answer: I am sorry to hear that. The person at the desk will read your message and call you.
sources: []
needs_person: true
"""

print("Model:", llm.model)
print("The system prompt has", len(SYSTEM_PROMPT.split()), "words")''')
both('md', '''**The output schema** is the form of the final answer, as in Lab 1B. We write it as a Pydantic class, and `strict_schema` turns it into the JSON schema that the model gets. Change the fields if your agent needs others, and then change the *Format* part of the system prompt too.''')
SCHEMA = '''class FinalAnswer(BaseModel):
    answer: str = Field(description="The answer for the %s, at most two short sentences.")
    sources: list[str] = Field(description="The ids of the chunks that were used.")
    needs_person: bool = Field(description="true if a person at the desk has to help.")

# This goes to the model together with every message
ANSWER_FORMAT = {"type": "json_schema", "json_schema": {
    "name": "FinalAnswer", "strict": True, "schema": strict_schema(FinalAnswer)}}

# The answer when the agent uses all its steps and is still not finished
NOT_FINISHED = FinalAnswer(answer="I could not finish this. A person will help you.", sources=[], needs_person=True)

print(json.dumps(strict_schema(FinalAnswer), indent=2))'''
fill('code', '# TODO: your fields\n' + SCHEMA % 'visitor', SCHEMA % 'tenant')

# ------------------------------------------------------------------------------------------------ 3
fill('md', '''## Step 3 · Prepare the knowledge

**Clean and parse.** Put your text here and write `## ` and a short title before each topic. From a PDF or a website, copy the text and paste it. The function removes empty lines, double spaces and page numbers. If your text has other rubbish, remove it there.''',
     '''## Step 3 · Prepare the knowledge

**Clean and parse.** This is the text of the house handbook, copied from its three pages. The function removes empty lines, double spaces and page numbers.''')
CLEAN = '''
def clean(text):
    good_lines = []
    for line in text.split("\\n"):
        line = " ".join(line.split())          # many spaces become one
        if line == "" or line.startswith("Page "):
            continue                           # skip this line
        good_lines.append(line)
    return "\\n".join(good_lines)

os.makedirs("documents", exist_ok=True)
clean_documents = {}
for name, text in DOCUMENTS.items():
    clean_documents[name] = clean(text)
    # Keep the clean text as a file, because it belongs in your repo
    with open(f"documents/{name}.txt", "w", encoding="utf-8") as file:
        file.write(clean_documents[name])
    print(name, "·", len(text), "characters before,", len(clean_documents[name]), "after")'''
fill('code', '''# TODO: your documents. A name, and the text with "## " before each topic
DOCUMENTS = {
    "desk-rules": """
# Rules of the lost and found desk

## How long we keep things
We keep lost things for   30 days. After that we give them away.

Page 1 of 2

## Phones and wallets
To get a phone or a wallet back, you have to show your ID.

## Food and wet towels
Food and wet towels are thrown away every evening.

Page 2 of 2

## Opening hours of the desk
The desk is open from 8:00 to 22:00. On Friday it opens at 14:00.
""",
}
''' + CLEAN, '''DOCUMENTS = {
    "handbook": """
# House handbook of Olive House

## Water through a ceiling, a wall or the floor
Close the main water valve beside the front door, then phone extension 5.
The technician on duty comes within 60 minutes, day and night.

## Dripping tap or slow drain
It is repaired within 3 working days.

## No electricity in one room
Open the fuse box in the hall and push the switch up once. If it falls down again, leave it and
write to the desk. An electrician comes on the same day.

## Smell of burning or gas, or sparks
Leave the flat, use the stairs, phone the civil defence, then extension 5.

Page 1 of 3

## Air conditioner does not cool
It is repaired within 2 working days. In July and August it is the next day.
Filters are cleaned   free of charge in April and October.

## Lift
If the lift stops with somebody inside: hold the yellow button for 5 seconds and wait for the voice.
To move furniture with the lift, book it one day before.

## Quiet hours and drilling
Quiet hours are from 22:00 to 7:00. Drilling is allowed from Saturday to Thursday, 9:00 to 17:00,
and never on Friday.

## Parking
Each flat has one parking place. Guests can use the places G1 to G6 for at most 24 hours.

Page 2 of 3

## Keys and locked doors
A new door key costs 60 SAR and is ready on the next working day.
If you are locked out, the guard opens the door between 6:00 and 23:00 when you show your ID.
After 23:00 you need a locksmith and pay for it yourself.

## Rubbish and big things
Household rubbish goes to the room beside the garage. Sofas and other big things are collected
on the first Monday of the month.   Register them at the desk before.

## Paint and holes in the wall
Tenants can paint their walls. Holes up to 8 mm are allowed, but no holes in bathroom tiles.

## Pets
Cats and birds are allowed. Dogs are not allowed, small ones too.

Page 3 of 3
""",
}
''' + CLEAN)
both('md', '''**Chunk.** We cut each document where a new topic begins, at `## `. Every chunk gets an id, so that the answer can name its source. If a chunk is longer than about ten lines, give it a second `## ` title.''')
both('code', '''chunks = {}
for name, text in clean_documents.items():
    # [1:] skips the first piece, which is only the title of the document
    pieces = text.split("\\n## ")[1:]
    for number, piece in enumerate(pieces, start=1):          # enumerate counts the pieces: 1, 2, 3
        title, chunk_text = piece.split("\\n", 1)              # the first line, and the rest
        chunks[f"{name}.{number}"] = {"title": title, "text": chunk_text}

print(len(chunks), "chunks")
for chunk_id, chunk in chunks.items():
    print(chunk_id, "·", chunk["title"])
if not chunks:
    print('Write "## " and a short title before each topic in your documents.')''')
both('md', '''**Embed.** The Google embedding model turns each chunk into a vector, a long list of numbers that stands for its meaning. There is nothing to change here.''')
both('code', '''# The title belongs to the meaning, so we embed the title and the text together
texts = []
for chunk in chunks.values():
    texts.append(chunk["title"] + "\\n" + chunk["text"])

vectors = llm.embed(texts)
print(len(vectors), "vectors, each with", len(vectors[0]), "numbers")
print("The first 5 numbers of the first one:", vectors[0][:5])''')
both('md', '''**Index.** The index keeps each chunk together with its vector, so that we can search it. For a few hundred chunks a Python list is enough, and you do not need a vector database.''')
both('code', '''index = []
for chunk_id, vector in zip(chunks, vectors):          # zip walks through both together
    index.append({"id": chunk_id, "title": chunks[chunk_id]["title"],
                  "text": chunks[chunk_id]["text"], "vector": vector})

print("The index holds", len(index), "chunks. The first one:")
print(index[0]["id"], "·", index[0]["title"], "·", index[0]["text"])''')
fill('md', '''**Search by meaning.** The question becomes a vector too, and we take the closest chunks, as in Lab 2A. Change the question and check that the right chunk comes first.''',
     '''**Search by meaning.** The question becomes a vector too, and we take the closest chunks, as in Lab 2A. The question here has no word in common with the title of the right chunk.''')
SEARCH = '''def search_documents(question, how_many=3):
    question_vector = llm.embed([question])[0]
    # Compare the question with every chunk, and keep pairs of (score, place in the index)
    scores = []
    for place, entry in enumerate(index):
        scores.append((cosine(question_vector, entry["vector"]), place))
    # Highest score first, and only the best ones. The model does not need the vector
    found = []
    for score, place in sorted(scores, reverse=True)[:how_many]:
        entry = index[place]
        found.append({"id": entry["id"], "title": entry["title"], "text": entry["text"]})
    return found

for chunk in search_documents("%s"):
    print(chunk["id"], "·", chunk["title"], "·", chunk["text"])'''
fill('code', SEARCH % 'My brother wants his mobile back. What does he need?', SEARCH % 'Can I bring my puppy?')

# ------------------------------------------------------------------------------------------------ 4
fill('md', '''## Step 4 · Define the tools

The first tool is `search_documents` from Step 3. **Now write a tool of your own:** a normal Python function that looks something up or calculates. Read from invented data. When nothing is found, say what exists, so that the model can try again.''',
     '''## Step 4 · Define the tools

The first tool is `search_documents` from Step 3. **Our own tool** looks up the repairs of one flat. The handbook says how long a repair takes in general, and only this list knows when somebody comes. When nothing is found, it says so in words that the model can use.''')
fill('code', '''# TODO: your own data and your own function
FOUND_THINGS = [
    {"thing": "bag", "colour": "blue", "found_on": "Sunday"},
    {"thing": "phone", "colour": "black", "found_on": "Monday"},
    {"thing": "jacket", "colour": "red", "found_on": "Monday"},
]

def find_thing(thing):
    found = []
    for entry in FOUND_THINGS:
        if entry["thing"] == thing.lower():
            found.append(entry)
    if not found:
        return {"error": f"There is no {thing} in the list. We have: bag, phone, jacket."}
    return {"found": found}

print(find_thing("bag"))
print(find_thing("umbrella"))''', '''REPAIRS = [
    {"flat": 8, "problem": "air conditioner", "status": "planned", "technician_comes": "Thursday, 10:00"},
    {"flat": 14, "problem": "kitchen tap", "status": "done", "technician_comes": "was here on Monday"},
    {"flat": 23, "problem": "bedroom light", "status": "waiting for a part", "technician_comes": "no date yet"},
]

def repair_status(flat):
    found = []
    for entry in REPAIRS:
        if entry["flat"] == flat:
            found.append(entry)
    if not found:
        return {"error": f"There is no repair in the list for flat {flat}. The tenant can report one at the desk."}
    return {"repairs": found}

print(repair_status(8))
print(repair_status(30))''')
fill('md', '''**Describe the tools.** The model cannot see your functions. It reads only the name, the description and the typed inputs, as in Lab 3A. Write what comes back, and what the tool does not know.''',
     '''**Describe the tools.** The model cannot see the functions. It reads only the name, the description and the typed inputs, as in Lab 3A.''')
DESCRIBE = '''class SearchDocuments(BaseModel):
    question: str = Field(description="One complete question, in the words of the %(user)s.")

class %(form)s(BaseModel):
    %(field)s

search_tool = llm.tool(search_documents, SearchDocuments,
    description="%(search)s")
%(name)s_tool = llm.tool(%(name)s, %(form)s,
    description="%(own)s")

TOOLS = [search_tool, %(name)s_tool]                         # what the model reads
FUNCTIONS = {"search_documents": search_documents, "%(name)s": %(name)s}       # what our code runs
FORMS = {"search_documents": SearchDocuments, "%(name)s": %(form)s}            # the typed inputs

for tool in TOOLS:
    print(tool["function"]["name"], "·", tool["function"]["description"])'''
fill('code', '# TODO: the form and the description of your own tool, and its name in the three lists\n' + DESCRIBE % dict(
    user='visitor', form='FindThing', field='thing: str = Field(description="One word in English, for example bag.")', name='find_thing',
    search='The rules of the desk that fit a question: how long we keep things, ID, opening hours. It does not know what was found.',
    own='The things of one kind that are at the desk now, with colour and day. It does not know any rules.'), DESCRIBE % dict(
    user='tenant', form='RepairStatus', field='flat: int = Field(description="The number of the flat, for example 8.")', name='repair_status',
    search='The parts of the house handbook that fit a question: emergencies, repair times, keys, parking, pets, prices. It does not know single repairs.',
    own='The repairs of one flat: the problem, the status, and when the technician comes. Needs the flat number. It does not know any rules.'))
both('md', '''**The agent loop,** as in Lab 3A. The model reads everything and decides: use a tool, or answer. Our code runs the tool and gives the result back. After `max_steps` rounds the loop stops. There is nothing to change here.''')
both('code', '''# Runs one tool. A problem becomes text that the model can read, never a crash
def use_tool(name, arguments):
    if name not in FUNCTIONS:
        return {"error": "There is no tool " + name + ". Tools: " + ", ".join(FUNCTIONS)}
    try:
        checked = FORMS[name].model_validate_json(arguments)
    except ValidationError as problem:
        return {"error": str(problem)}
    return FUNCTIONS[name](**checked.model_dump())

def agent(message, max_steps=6):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": message}]
    tools_called = []
    # LIMIT: never more than max_steps requests
    for step in range(max_steps):
        # THINK: the model decides what to do next
        reply = llm.chat(messages, tools=TOOLS, response_format=ANSWER_FORMAT, effort="medium")
        # END: no tool call means that this is the final answer, as JSON
        if not reply.tool_calls:
            return FinalAnswer.model_validate_json(reply.content), tools_called
        messages.append(llm.assistant_turn(reply))
        for call in reply.tool_calls:
            # ACT: our code runs the tool
            result = use_tool(call.function.name, call.function.arguments)
            tools_called.append(call.function.name + " " + call.function.arguments)
            # OBSERVE: the result goes back to the model
            messages.append(llm.tool_result(call, result))
    return NOT_FINISHED, tools_called

print("The agent is ready. Its tools:", ", ".join(FUNCTIONS))''')

# ------------------------------------------------------------------------------------------------ 5
fill('md', f'''## Step 5 · Test prompts

Write five messages as your users would write them, and run them. Read the tools first and then the answer: did the agent use the right tool, and is the answer in its result? If the notebook prints *429: waiting*, it goes on by itself.

**Finished?** Run everything once more from the top. Then **File → Download → Download .ipynb** and put the notebook with its outputs into your public repo, together with the folder `documents` and a short README. Check that no key is in it, and send the link with [the project form]({SITE}/project/#team).''',
     '''## Step 5 · Test prompts

Five messages as tenants would write them. For each one we see the tools that the agent called, and its final answer as JSON.''')
RUN = '''
for kind, message in TEST_PROMPTS:
    print("=====", kind)
    print("MESSAGE:", message)
    answer, tools_called = agent(message)
    print("TOOLS CALLED:", len(tools_called))
    for tool_call in tools_called:
        print("   ", tool_call)
    print("FINAL ANSWER:", answer.model_dump_json(indent=2))
    print()'''
fill('code', '''# TODO: your five messages. Keep the five kinds
TEST_PROMPTS = [
    ("needs the documents", "How long do you keep my jacket?"),
    ("needs the other tool", "hi did you find a blue bag??"),
    ("needs both", "I lost my black phone. Is it there, and what do I need to bring?"),
    ("has no answer", "Do you sell swimming goggles?"),
    ("free", "متى يفتح المكتب يوم الجمعة؟"),
]
''' + RUN, '''TEST_PROMPTS = [
    ("needs the documents", "hi, water comming from the celing in the bathroom since 10 min, its getting worse!!"),
    ("needs the other tool", "is my kitchen tap finished? flat 14"),
    ("needs both", "My AC still blows warm air, flat 8. How long can this take, and when does somebody come?"),
    ("has no answer", "What is the wifi password in the lobby?"),
    ("free", "أقدر أجيب كلب صغير للشقة؟"),
]
''' + RUN)


def build(which):
    nb = new_notebook()
    nb.metadata = {'kernelspec': {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'},
                   'language_info': {'name': 'python'}, 'colab': {'provenance': []}}
    for i, (kind, *versions) in enumerate(CELLS, 1):
        src = versions[which == 'example']
        cell = new_markdown_cell(src) if kind == 'md' else new_code_cell(src)
        cell.id = f'{which}-{i:02d}'
        nb.cells.append(cell)
    nbformat.validate(nb)
    return nb


def check(nb):
    """Every code cell is valid Python, and has text before it."""
    from IPython.core.inputtransformer2 import TransformerManager
    for before, cell in zip([None, *nb.cells], nb.cells):
        if cell.cell_type == 'code':
            compile(TransformerManager().transform_cell(cell.source), cell.id, 'exec')
            assert before is not None and before.cell_type == 'markdown', cell.id


def write(nb, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        nbformat.write(nb, fh)


def main():
    starter, example, note = build('starter'), build('example'), 'no outputs yet: run with --run'
    check(starter), check(example)
    write(starter, STARTER)
    if os.path.exists(EXAMPLE):
        old = nbformat.read(EXAMPLE, as_version=4)
        if [c.source for c in old.cells] == [c.source for c in example.cells]:
            example, note = old, 'saved outputs kept'
    write(example, EXAMPLE)
    print(f'starter.ipynb and example/project.ipynb written, {len(CELLS)} cells each, all valid Python.', note)


def run():
    from llm import find_key
    from nbclient import NotebookClient
    nb = build('example')
    check(nb)
    paid = find_key('GEMINI_API_KEY_PAID')
    if not paid:
        sys.exit('NOT RUN: no paid key')
    work = tempfile.mkdtemp(prefix='project-')
    with open(os.path.join(work, 'llm.py'), 'w', encoding='utf-8') as fh:
        fh.write(open(os.path.join(ROOT, 'labs', 'llm.py'), encoding='utf-8').read())
    original = [c.source for c in nb.cells]
    for c in nb.cells:
        if c.cell_type == 'code':
            c.source = re.sub(r'^[!%](pip|wget).*$', 'pass', c.source, flags=re.M)
    env = {k: v for k, v in os.environ.items() if not k.endswith('_API_KEY')} | {'GEMINI_API_KEY': paid, 'GEMINI_API_KEY_PAID': paid, 'PYTHONUTF8': '1'}
    start = time.time()
    NotebookClient(nb, timeout=300, kernel_name='python3', allow_errors=True, resources={'metadata': {'path': work}}).execute(env=env)
    errors = []
    for c, src in zip(nb.cells, original):
        c.source = src
        c.metadata.pop('execution', None)
        if c.cell_type == 'code':
            errors += [f'{c.id}: {o.ename}: {o.evalue[:300]}' for o in c.outputs if o.output_type == 'error']
            text = ''.join(o.text for o in c.outputs if o.output_type == 'stream' and o.name == 'stdout')
            text = re.sub(r'^  connection problem: waiting.*\n', '', text, flags=re.M)          # the wifi of this laptop
            c.outputs = [nbformat.v4.new_output('stream', name='stdout', text=text)] if text else []
            print(f'--- {c.id}\n{text}')
    blob = nbformat.writes(nb)
    if paid in blob or re.search(r'AIza[\w-]{20,}|AQ\.[\w-]{20,}', blob):
        sys.exit('A KEY IS IN THE OUTPUT. Nothing was saved.')
    if re.search(r'[A-Za-z]:\\+Users|/home/|AppData', blob):
        errors.append('a local path is in the output')
    print(f'== {time.time() - start:.0f} s, {len(errors)} errors', *errors, sep='\n   ')
    if errors:
        sys.exit('Nothing was saved.')
    write(nb, EXAMPLE)
    for name in os.listdir(os.path.join(work, 'documents')):
        os.makedirs(os.path.join(ROOT, 'project', 'example', 'documents'), exist_ok=True)
        with open(os.path.join(ROOT, 'project', 'example', 'documents', name), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(open(os.path.join(work, 'documents', name), encoding='utf-8').read())
    print('saved in project/example')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    run() if '--run' in sys.argv else main()
