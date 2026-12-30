"""course.py: the facts every page builder shares. Change them here, then run the builders."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COURSE = 'Building Applications on Large Language Models'
REPO = 'mibnrashid/SDAIA_LLMApplications'

DAYS = {
    1: dict(when='Sunday 27 December', title='Talk to the model', tone='teal',
            theme='“It speaks beautifully. Why can my program not use what it says?”',
            text='What an LLM application is, how a model writes, choosing one and reading its price, the first call, prompts that hold, and replies your code can read.',
            pdf='Day1_Talk_to_the_model.pdf'),
    2: dict(when='Monday 28 December', title='Give it knowledge', tone='ink',
            theme='“It answered with confidence, and the rule had changed.”',
            text='What goes in the context window, memory, cutting documents, keyword and meaning search, measuring the search, and answers that show their source.',
            pdf='Day2_Give_it_knowledge.pdf'),
    3: dict(when='Tuesday 29 December', title='Give it tools', tone='bright',
            theme='“It said the petition was sent. Nothing was sent.”',
            text='Tool calling step by step, tools a model can use well, workflows, agents and when to stop them, and MCP for sharing tools between apps.',
            pdf='Day3_Give_it_tools.pdf'),
    4: dict(when='Wednesday 30 December', title='Prove it, protect it, ship it', tone='teal',
            theme='“It worked once, on my laptop, with my question.”',
            text='Test cases and checks, a model as grader, attacks and defences, where the time and money go, and a small web app with a log.',
            pdf='Day4_Prove_protect_ship.pdf'),
    5: dict(when='Thursday 31 December', title='Show it', tone='ink',
            theme='“Seven minutes, a live demo, and one thing that failed.”',
            text='Revision in pictures at 9:00, the theory exam at about 9:30, other kinds of agents, project time with Musa, then the presentations after lunch and the post-test.',
            pdf='Day5_Show_it.pdf'),
}

LABS = [
    ('1A', 1, 'Before lunch and after', 'Your first calls',
     'Call a model from Python, count and price the same text in English and Arabic, see the odds change with temperature, prove that it forgets, then compare two prompts on ten messages.'),
    ('1B', 1, 'Afternoon', 'From message to data',
     'Ask for JSON and watch it break, write the form your program needs, catch a repair while it happens, and count valid and correct replies on real student messages.'),
    ('R1', 2, 'First hour, in pairs', 'Build a small app',
     'Reviews Day 1. You build the assistant of a café: a chat that remembers, a form for the order, and a screen that trusts the form. The Python is given, and you write the lines about the model. Then another pair tries to break your app.'),
    ('2A', 2, 'New version', 'Find the right rule',
     'A student uses other words than the rule. Read a rule file, cut it into rules, search by words and see where that fails, turn text into numbers, and search by meaning, in Arabic too.'),
    ('2B', 2, 'New version', 'An answer you can trust',
     'Ask the model without the rules and then with them, get the answer as a form with its sources, check the sources in code, leave out the old rule, and decide when to say "I do not know".'),
    ('2C', 2, 'New', 'Make it better',
     'Does a change help or hurt? Measure the search on 20 questions, try keyword search and both together, repair a follow-up question, keep facts about the student, and count at the end.'),
    ('R2', 3, 'First hour, in pairs', 'Build a small RAG app',
     'Reviews Day 2. You build an assistant that answers from the rules of a gym. The Python is given, and you decide where to cut, how many chunks to send, what the prompt says, and when the app says no.'),
    ('3A', 3, 'Morning and after lunch', 'Tools and an agent by hand',
     'Give the model four tools, run one call yourself step by step, break a tool description on purpose, then write the loop with a step limit and read its trace.'),
    ('3B', 3, 'Afternoon', 'The same tools with MCP',
     'Move the tools to a small MCP server, call them with no model at all, let the agent use them, and compare the agent with a fixed workflow: steps, tokens and time.'),
    ('R3', 4, 'First hour, in pairs', 'Build the skeleton of your project',
     'Reviews Day 3. You build an agent for a small hotel. The Python is given. You describe the tools, set the limit, read the trace and repair a bad tool. Then you put in your own project.'),
    ('4A', 4, 'Morning', 'Test it',
     'Turn questions into test cases, check answers with code, score by group, change one thing and compare, then test a model as grader against people.'),
    ('4B', 4, 'Afternoon', 'Break it, protect it, ship it',
     'Attack your own assistant, watch a poisoned page work, move the defence into code, price 1,000 requests, and open a small web app with sources and a log.'),
]

VISUALS = [
    ('next-token', 1, 'Temperature changes the probabilities', 'Move the temperature and watch the probabilities change. The scores stay the same.'),
    ('tokens', 1, 'Tokens in English and Arabic', 'The same meaning in English and Arabic, with the tokens counted.'),
    ('schema-gate', 1, 'Validation, repair and exit value', 'A message becomes a form. Loosen a rule and see what slips through.'),
    ('context-window', 2, 'What fits in the context window', 'Add turns and documents until something has to leave.'),
    ('chunker', 2, 'Chunk size and overlap', 'Change the size and the overlap. Watch the rule and its exception.'),
    ('meaning-map', 2, 'Embeddings: a map of the rules', 'A question lands near the sections that mean the same, in either language.'),
    ('rank-merge', 2, 'Reciprocal rank fusion', 'Keyword search and meaning search give two lists, and the ranks make one.'),
    ('refuse-line', 2, 'Refusal threshold', 'Move the threshold and see both kinds of mistake.'),
    ('tool-call', 3, 'A tool call, message by message', 'Follow one message between the student, the app, the model and the tool.'),
    ('agent-loop', 3, 'The agent loop', 'Reason, act, observe, and a list of messages that keeps growing.'),
    ('mcp-wiring', 3, 'The N × M problem', 'Add an app or a tool, with MCP and without it.'),
    ('before-after', 4, 'Results by group', 'Two versions on the same test cases.'),
    ('one-stream', 4, 'Indirect prompt injection', 'A false sentence in a page reaches the model. Turn on each defence.'),
    ('request-timeline', 4, 'Latency of one request', 'Which change saves time, and which one only feels faster.'),
]


def exists(path):
    return os.path.exists(os.path.join(ROOT, path))


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    print('wrote', path)
