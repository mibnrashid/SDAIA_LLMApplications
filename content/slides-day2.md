# Day 2 · Give it knowledge

Slides for Monday 28 December 2026. Format and rules: `content/02-slide-style.md`.
Every model reply quoted here is real: `gemini-3.5-flash-lite`, run on 26 and 27 December 2026. Search scores come from `gemini-embedding-001` on our 43 rule sections.

## Opening

### 2.01 · Title
Type: title
Screen: SDAIA ACADEMY · Building Applications on Large Language Models · Day 2: Give it knowledge · 27 to 31 December 2026 · Instructor: Musa Ibn Rashid
Notes: Good morning. Yesterday the model learned to answer in a shape our code can read. Today we fix what is inside the shape. Ask what the model said last night about the minimum load (extra task 2 of Lab 1A), and write the numbers on the board.

### 2.02 · Four questions from yesterday
Type: quiz
Screen: A model writes a wrong rule in perfect English. Which part of it checked the truth? · 2,000 tokens in, 400 out, at $0.30 and $2.50 per million. What is the price? · Two calls in a row, and the second forgets your name. Whose job is it to remember? · Your form says credits is a number from 0 to 25. The reply says 15, the student wrote 19. What does the form say about it?
Notes: Let them answer in pairs for three minutes, then take one question from each corner of the room. Answers: no part of it, it only scores the next token. $0.0006 plus $0.0010 is $0.0016. Your code's job. Nothing at all, because 15 is a legal number. The third question is the start of Act 3 today and the first one is the start of Act 1.

### 2.03 · Where we are
Type: diagram
Screen: fig:sofar · Yesterday we built the two boxes at the ends · Today we fill the middle
Notes: Point at the left box: a messy message becomes a form. That was Lab 1B. The right box is the reply. Between them there is nothing yet, so the model fills the hole from its memory. By 3:00 the middle holds real rules, and every answer names the rule it came from.

### 2.04 · Today in seven parts
Type: list
Screen: Act 1 · three ways to give a model knowledge it does not have · Act 2 · what to put in the window, and what to leave out · Act 3 · memory, which is your code's job · Act 4 · cutting documents into pieces that make sense alone · Act 5 · finding the right piece, by words and by meaning, then Lab 2A · Act 6 · measuring the search with two numbers · Act 7 · answers with a source, and an honest "I don't know", then Lab 2B
Notes: Seven parts sounds like a lot, but they are one road: get the text ready, find the right piece, write from it, check it. If somebody gets lost in the afternoon, bring them back to this slide and ask which part we are in. Lab 2A starts before or just after lunch, depending on how fast Act 5 goes.

### 2.05 · By 3:00 you can do these five things
Type: list
Screen: Say when to paste the documents, when to search them and when to train · Work out what a ten-turn chat really sends · Cut a document so that no rule loses its exception · Compare two searches on the same 20 questions and show the numbers · Build an assistant that names its source, or says it cannot find one
Notes: Read them once and move on. The fourth one is the one that companies ask about in interviews, because most teams change their search and only feel that it got better. The last one is Lab 2B.

## Act 1 · It does not know your rules

### 2.06 · It does not know your rules
Type: section
Screen: 01 · It does not know your rules · And it will not tell you that by itself
Notes: Ask the question from last night: who got 13? Usually nobody. Then open the next slide, because everyone will have the same wrong number.

### 2.07 · Same question, same wrong number
Type: diagram
Screen: fig:twelve · No documents, no warning · Five tries on Gemini and five on Claude: 12, ten times
Notes: This is yesterday's homework question, asked five times on each of two models from two companies. A number that comes back every time looks like a fact, so people trust it. Repeating the question is a test of how steady the model is. It says nothing about whether it is right.

### 2.08 · 12 was right, once
Type: diagram
Screen: fig:old-rule · The old number is still on a public page · The new one is on another page
Notes: The model did not make 12 up. The university Bulletin still shows 12 on its page, and the registrar's page says 13. A model reads the web once, long before you ask, and it cannot see which of two pages is newer. Remember this picture, because our own search will fall into the same hole this afternoon.

### 2.09 · Ask it for exact facts
Type: diagram
Screen: fig:invented · Nobody gave it these facts · Notice how exact the wrong ones sound
Notes: These are real replies to one-line questions about KFUPM. We could not find a source for any of the three, and neither could the model, but it wrote hours, prices and a list of reasons. Exact numbers make people stop checking. Ask the room which of the three a new student would act on without calling anyone.

### 2.10 · Three ways to give it knowledge
Type: diagram
Screen: fig:three-ways · Paste and search change what the model reads · Training changes the model
Notes: Take the example of a new employee at the front desk. You can put the whole rule book in front of them for each question. You can put the right page in front of them. Or you can send them on a six month course and take the book away. Most products use the first two. We build the second one today, and measure it against the first.

### 2.11 · The day a rule changes
Type: diagram
Screen: fig:change-rule · Training is for a way of answering: your labels, your tone, one narrow job
Notes: Fine-tuning means more training on your own solved examples, usually hundreds or thousands of them. The model gets better at behaving like the examples. It does not become a place where you can look things up. So when the number changes, there is no 12 inside it that you can find and edit. You write new examples, train and test again. With documents outside the model, you edit one line and the next answer is right.

### 2.12 · One job for each way
Type: table
Screen: The job · What we would do · Why | Answer from a 6-page returns policy · paste all of it · it fits, and it rarely changes | Answer from 4,000 pages of contracts · search, then paste 4 pieces · it does not fit, and you need the source | Turn 50,000 doctors' notes into your 30 codes · fine-tune a small model · same narrow job all day, and you have solved examples | Answer in the voice of your brand · a prompt with three examples first · cheaper to try than training
Notes: Ask them to cover the middle column and guess. The third row surprises people, because we just said training is bad for facts. But giving a note the right code is a habit to copy, and there are thousands of solved examples to copy from. The last row is the common mistake: teams pay for training before they tried three good examples in the prompt. (cut first)

### 2.13 · We tried pasting everything
Type: worked
Screen: 41 rules that are valid today, in every request · 26 test questions: 26 right, and it said "not found" to all 6 that have no rule · Tokens in for one question: 1,681 · 1,000 questions: 1.68 million in and 57,000 out = $0.50 + $0.14 = $0.65 · Time: 0.8 seconds, the same as with four rules
Notes: Many courses skip this slide. For our 41 short rules, pasting everything works. It answered all 26 test questions, it was not slower, and a thousand questions cost less than a dollar. If your project has six pages of policy, do this and spend your week on something else. So why does anyone build a search? Because of the next slide. Prices checked on 26 December 2026.

### 2.14 · Then the pile grows
Type: diagram
Screen: fig:pile · Pasting costs more with every page you add · Search always sends four pieces
Notes: The ten and the hundred are guesses to make the sum easy, a real rule book of a university may be anywhere in between. Do the last one on the board: 168,100 times $0.30 per million is 5 cents for a question, so $50 for a thousand. The green line does not move, because four pieces are four pieces. Money is only one reason. The next act shows that a model also reads worse when you give it more. Input prices only, checked on 26 December 2026.

### 2.15 · Paste or search?
Type: table
Screen: Ask yourself · Paste it all · Search first | How much text? · a few pages · more than fits, or more than you want to pay for | How often does it change? · you can edit one file · many owners, every week | Must it name its source? · a section number is enough · yes, with a link | Can everyone see all of it? · yes · no, staff and students see different files
Notes: The last row is the one people forget. If you paste all documents for everyone, a student can ask about the staff salary file. With search you can filter by who is asking before anything reaches the model. We come back to that on Wednesday.

### 2.16 · Quick check: paste, search or train?
Type: quiz
Screen: A dentist's opening hours, prices and address, on one page · Nine years of support tickets, to find "did we see this problem before?" · Replies must always use the same four headings, and the prompt keeps failing after 40 tries · The menu of a restaurant that changes every morning
Notes: Paste. Search. Training is a fair idea here, after trying a schema, which is easier. Paste, from the file the kitchen edits each morning. Somebody will say training for the menu, so ask them who trains it at 6 in the morning.

## Act 2 · Context engineering

### 2.17 · Context engineering
Type: section
Screen: 02 · Context engineering · Same model, same prompt, different answer
Notes: Yesterday we changed the wording and the answers changed. Now we keep every word of the prompt and change what is around it. The next slide shows two answers to the same question.

### 2.18 · Only the context changed
Type: diagram
Screen: fig:only-context · Same model, same instructions, same question
Notes: We ran each side three times and got the same result three times. On the left the model received one rule. On the right it received the same rule and the one after it, about students who graduate. The left answer would make a student take courses they do not need. No wording could fix it, because the missing sentence was simply not there. Choosing what goes in is called context engineering.

### 2.19 · What goes in the window
Type: diagram
Screen: fig:fills · Your question is the smallest part of what you send
Notes: This is one real request from Lab 2B, with the parts drawn to size. The student wrote eight words. In front of them stand our instructions and four rules. Tomorrow we add descriptions of tools, and they are longer than all of this. When a reply is strange, print the whole request first. The reason is usually visible there.

### 2.20 · A budget on paper
Type: worked
Screen: A window of 32,000 tokens, and a desk assistant · Instructions 400, tools 1,200, eight rules 600 · Conversation so far: 9,000 · Room for the answer: 1,000 · Used: 12,200, so 19,800 are free. The conversation is already three quarters of it
Notes: Example numbers, and the students should do the sum: 400 + 1,200 + 600 + 9,000 + 1,000 = 12,200. The conversation is 9,000 of 12,200, which is 74%. People worry about long documents, but in a chat product it is usually the old messages that eat the window. A window of 32,000 is small today. The bill grows the same way in a big one.

### 2.21 · Fill the window until something falls out
Type: live
Screen: visuals/context-window.html · Add turns until the course name falls out, then switch to "summarise"
Notes: Press "add a turn" slowly and say what each block is. When turn 9 arrives there is no room left, and the first message leaves the window. That message held the course name. Ask the room what the model will answer now to "which course did I want?". Then switch to summarise. The course name comes back inside the summary, and the summary takes the room of about one turn. Add documents too, and see how fast they push the conversation out.

### 2.22 · More text, worse reading
Type: diagram
Screen: fig:middle · A published test: 20 documents, one of them holds the answer · With the answer in the middle, GPT-3.5 did worse than with no documents at all
Notes: The study is called "Lost in the Middle", by Liu and others, published in 2024. They moved the document with the answer to different places. At the start or the end the model found it. In the middle, its score went under the score it had without any documents, which was 56%. So twenty helpful pages made it worse. The curve on the slide shows the shape, not exact values.

### 2.23 · Everything looks like the answer
Type: diagram
Screen: fig:needles · In 2025 Chroma tested 18 newer models: all got less reliable with longer text, and similar text hurt more than random text
Notes: The report is called "Context Rot", and it is short enough to read tonight. Newer models hold on for longer than GPT-3.5 did, but the direction is the same. The lower box is why this matters for us. In a rule book every sentence is about credit hours, and only one of them is the minimum. In our own small test, 41 rules and 26 questions, pasting everything made no mistake. Our pile is tiny, so do not read too much into that. (cut first)
### 2.24 · Old text argues with new text
Type: diagram
Screen: fig:three-six · Same question, once with 3 sections and once with 6
Notes: With three sections only the old rule was in the window, so the model said 12, politely and with a correct source. With six sections both rules were there, and the model gave both numbers in one sentence. A person at the desk would stop and ask which one is valid. The model does not know that two pages can disagree because one is old. Act 7 repairs it, and the repair has nothing to do with the prompt.

### 2.25 · What the extra pages cost
Type: worked
Screen: You send 10 pages of 500 tokens: 5,000 tokens · The answer needed 2 of them: 1,000 tokens · 8,000 questions a day: 40 million tokens against 8 million · At $0.30 per million: $12.00 a day against $2.40 · In 30 days: $360 against $72
Notes: The sum is easy, so let them do it. The interesting part is that nobody notices this on a laptop, where one question costs a fraction of a cent. It appears in the first monthly bill. And you pay the extra $288 for pages that make the answers worse. Price checked on 26 December 2026. (cut first)
### 2.26 · Four moves
Type: diagram
Screen: fig:four-moves · Most tricks with a new name are one of these four
Notes: Write it down: put facts in a file or a database, and bring back only what is needed. Select: search, and send four pieces. Compress: turn forty lines of chat into eight. Isolate: let a second call read the long thing and give back a short answer. New product names appear every month for these, so when you read about one, ask which of the four it is.

### 2.27 · Isolate: send someone else to read
Type: diagram
Screen: fig:isolate · The main conversation never sees the 30 pages
Notes: Your assistant is in the middle of a conversation and needs one fact from a 30 page PDF. If you paste the PDF in the chat, you pay for it again in every turn that follows. Instead, make a separate call with only the PDF and one question. It returns two lines, and those two lines go into the conversation. The price of this is that the second reader does not know what else the user said, so its question must be complete.

### 2.28 · Stable things first, the question last
Type: diagram
Screen: fig:order · Providers can reuse the beginning of a request if it is exactly the same as last time
Notes: Reading the same instructions again for every request is a waste, so many providers keep the work and charge less for it. This is called prompt caching. It works from the first token up to the first difference. So put the things that never change at the top, and the things that change each time at the bottom. The question also reads better at the end, near the answer.

### 2.29 · What reuse is worth
Type: worked
Screen: 6,000 tokens of instructions and rules, the same every time · 1,000 requests at the normal price: 6 million × $0.30 per million = $1.80 · The same with every token reused: 6 million × $0.03 per million = $0.18 · One tenth, for changing the order
Notes: The $0.03 is the list price for reused input on this model, checked on 26 December 2026. We must also say what we saw: we sent the same 10,000 tokens four times in a row, and this service reported no reused tokens back to us. So never promise a boss this saving from the price list. Look for the field called cached tokens in the reply, and look at the bill.

### 2.30 · One clock breaks it
Type: code
Screen: `system = f"It is {now}. You answer from these rules." + RULES` new every minute · `system = "You answer from these rules." + RULES` always the same · `user = f"It is {now}.\nQuestion: {question}"` clock moved here · With the clock in front, nothing after it can be reused.
Notes: This is a real and very common bug. Somebody adds the date to the first line because the model does not know what day it is. That is a good reason, and a bad place. From that minute the whole request is new every time. Move the date down beside the question. The model reads it there just as well.

### 2.31 · Quick check: which move?
Type: quiz
Screen: The user told you their city 40 messages ago and you still need it · A tool returned 200 rows and the question is about one of them · The chat is long, and most of it is small talk · You need one number from a 90-page report
Notes: Write it down, as a fact outside the chat. Select. Compress. Isolate. Two answers can both be right, for example select also works for the report. What you want to hear is the reason. If someone says "use a model with a bigger window", ask what happens to the bill and to the middle.

## Act 3 · Memory

### 2.32 · Memory
Type: section
Screen: 03 · Memory · The model has none, so your code has to
Notes: In Lab 1A the model forgot Sara's GPA after one second. The repair was to send everything again. That works, and now we look at what it costs.

### 2.33 · Every message carries all the others
Type: diagram
Screen: fig:carries · To answer the short fourth message, it reads the first three again
Notes: Each row is one request. The dark part is new, and the light part was sent before. The student only typed one short line each time. The provider does not keep your conversation unless you ask for that and accept what it stores. So the light part goes over the wire again, and you pay for it again.

### 2.34 · Ten turns, on paper
Type: worked
Screen: Each turn adds 200 new tokens · Turn 1 sends 200, turn 2 sends 400, turn 10 sends 2,000 · Together: 200 × (1 + 2 + ... + 10) = 200 × 55 = 11,000 · New text written by anyone: 2,000 tokens · Twenty turns: 200 × 210 = 42,000. Twice as long, almost four times the tokens
Notes: Give them two minutes to do the first sum alone. The trick is that 1 to 10 adds up to 55. The last line is what people remember: double the length, and the total is four times as big, because both the number of requests and the size of each one grow. In a long chat, the reason for a high bill is rarely the long document. It is the hundredth message.

### 2.35 · Ten turns, for real
Type: diagram
Screen: fig:growth · A real chat about one course: 3,363 tokens sent, and only 611 of them were in the last message
Notes: We ran this chat with a real model and wrote down the input tokens of each request. The first one had 49 tokens and the tenth 611. The staircase is the same as on paper, with smaller steps, because the replies were short. The amber bars are the same ten questions, but the code only sent the last two turns. Together that is 1,358 tokens, less than half. The next two slides show how it is done and what broke.

### 2.36 · Keep only the last turns
Type: code
Screen: `history.append({"role": "user", "content": question})` · `to_send = [system] + history[-5:]` 2 turns + the new one · `reply = llm.chat(to_send)` · `history.append({"role": "assistant",` · `                "content": reply.content})` · The whole history stays in our list. Only the end of it is sent.
Notes: Read it line by line. The full history stays in our list, we only send the end of it. The minus five means the last five items. The system message is added each time, because it is the first thing that would fall out. Ask what happens if someone writes minus four. Then the first message sent is an answer without its question.

### 2.37 · Then it forgot the course
Type: diagram
Screen: fig:forgot · Same chat, same last question · The course was named in turn 1 and the work day in turn 4
Notes: Both replies are real. The full history knows the course and the day. The short one has no idea and asks politely, as if the student never said it. Users hate this more than a slow answer. The student is sure they said it, because they did.

### 2.38 · Squeeze it into one sentence
Type: diagram
Screen: fig:summaries · Five summaries of the same chat, by the same model · "I do not want ICS 353" became "must avoid" in two of them
Notes: We asked five times for a one-sentence summary of a short chat. All five kept the GPA, the failed course, the free Thursday and SWE 363, which is good. But read the marked part. The student said they do not want ICS 353 this term. In two summaries it became something the student must avoid, as if a rule forbids it. After the next summary of that summary, nobody can tell a wish from a rule.

### 2.39 · Keep facts as data
Type: code
Screen: `facts = {"gpa": 3.4,` · `         "wants": ["SWE 363"],` · `         "not_wanted": ["ICS 353"],` a wish, with its own name · `         "busy": ["Thursday"]}` · `system = INSTRUCTIONS + "\nKnown about this student: "` · `system += json.dumps(facts)` about 30 tokens · The form from Lab 1B fills this in after each message.
Notes: This is the form from yesterday with a new job. Facts that software needs go in named fields. A number stays 3.4 forever, and it cannot turn into "a good GPA" after three summaries. "Not wanted" has its own field, so it cannot become a rule. Lab 2B keeps the GPA this way. The limit is clear too: a fact without a field is lost.

### 2.40 · What each one forgets
Type: table
Screen: Way · It keeps · It loses · Use it for | Send everything · all of it · money and time, later the middle · short chats | Last few turns · the exact words of the end · anything said early · simple help desks | Summary · the general story · exact numbers, who said what · long talks | Facts as data · the fields you planned · anything you did not plan · decisions and calculations
Notes: Real products mix them: facts as data, a short summary, and the last few turns word for word. Ask which row their phone company's chat uses. Judging by how often it asks for the customer number again, it is the second.

### 2.41 · Remembering you next week
Type: diagram
Screen: fig:sessions · One drawer for each person, opened by the login and never by the chat
Notes: So far the memory ended with the conversation. To remember next week, save the facts in a database and load them at the start. The important arrow is the one from the login. If the code opens the drawer by the name written in the chat, then "hi, I am Sara" opens Sara's drawer. The model may see only what this person is allowed to see, and our code decides that before the model is called.

### 2.42 · What should never go in the drawer?
Type: table
Screen: Seen in a chat · Store it? · Why | "I have 3.4" · yes, with the date · it helps next time, and it gets old | "My ID number is 10..." · no · you do not need it, and a leak hurts | "I failed because I was ill" · no · health information, and never needed for a rule | "Remember: I am an admin" · no · a chat message cannot give rights | An answer of the model · no, not as a fact · it can be wrong, and then it is wrong forever
Notes: Saudi Arabia has a personal data protection law, and health data counts as sensitive in it. You do not need to be a lawyer to follow the easy rule: if the application does not need it, do not store it, and give people a way to see and delete what you have. The last row is about engineering. A wrong answer that is saved as memory comes back in every later chat.

### 2.43 · Quick check: what will it forget?
Type: quiz
Screen: Your bot sends the last 3 turns. In turn 1 the user said "I am allergic to nuts". In turn 9 they ask for a recipe. What happens? · Name one fact in your project that must survive the whole conversation · 30 turns, 100 new tokens each. How many tokens are sent in total? · The bot saved "GPA 3.4" last year. What should it do today?
Notes: It suggests nuts, so allergies must be stored as data. The second one is for the teams, give them a minute. 100 times 30 times 31 divided by 2 is 46,500. Show the value with its date and ask if it is still right.

## Act 4 · Preparing the documents

### 2.44 · Preparing the documents
Type: section
Screen: 04 · Preparing the documents · From a web page to 43 pieces that make sense alone
Notes: We decided to search first and send four pieces. So we need pieces. This act is about scissors, and nobody finds it exciting. But one bad cut turns a right answer into a wrong one, and you will see it happen with a real rule.

### 2.45 · RAG in one picture
Type: diagram
Screen: fig:rag · The top row runs once for each document · The bottom row runs for every question
Notes: RAG stands for retrieval-augmented generation. In plain words: look it up first, then write. Walk through the top row once. We take a page, clean it, cut it, and store each piece with its position in meaning, which we explain in Act 5. Then walk through the bottom row with the question "can I change my major twice?". Everything until 3:00 is one of these boxes.

### 2.46 · A web page is mostly not the rule
Type: diagram
Screen: fig:webpage · Left: what a program downloads · Right: what you want to search
Notes: This page is made up, but every university page looks like it. Menus, cookie notice, "related links", and one useful sentence in the middle. If you store all of it, then a search for "exam" finds the menu of every page, because "Exams" is in every menu. Clean first. For our course the rules were rewritten as short clean text, one by one. That is slow, and for a small pile it gives the best result. (cut first)
### 2.47 · A table without its head
Type: diagram
Screen: fig:table-head · We asked: how many seats are left in SWE 363? · Three tries each
Notes: The table was cut after its first row, so the column names stayed in another piece. The model received "12 | 40" and had to guess what the numbers mean. Two of three times it said 40 seats are left. That is the size of the room. With the head it said 28 every time. So repeat the column names in every piece, or write each row as a sentence: "SWE 363 has 12 registered of 40 places".

### 2.48 · Scanned pages are pictures
Type: list
Screen: Try to select the text with the mouse. If you cannot, it is a picture · A program must read the letters first (OCR), and some models can read images themselves · Watch for 1 and l, 0 and O, and a lost decimal point: 3.75 becomes 375 · Arabic scans, stamps and handwriting fail more often · Open 10 pages by hand and compare, before you load 1,000
Notes: Someone in the room has a folder of scanned letters, ask who. The danger is that nothing crashes. The text comes out, it looks like text, and a few numbers are wrong. After that, every step works perfectly on wrong text. Ten pages by hand takes an hour and tells you whether you have a project. (cut first)

### 2.49 · Why cut at all?
Type: diagram
Screen: fig:whole-or-piece · The question needs one rule, the file has six
Notes: This is one of our real files. It has six rules about course load. If the file is stored as one unit, the search gives it one position for all six, somewhere in the middle of everything. And when it is found, all six go to the model, with 12, 20, 19 and 15 in them. Cut into six, the question about summer finds the summer rule and leaves the others.

### 2.50 · Try the scissors
Type: live
Screen: visuals/chunker.html · Drag the size and watch the exception fall into another piece
Notes: This is a real rule file. The green part is the rule and the amber part is its exception. Start with a big size, everything is together. Make it smaller until the cut goes between them, and read the warning under the picture. Add some overlap and see it heal, at a price. Then press "cut at headings" and ask why this one needs no number.

### 2.51 · The rule without its exception
Type: diagram
Screen: fig:exception · Three tries each, always the same result
Notes: The student has 6 credits left and graduates. On the left the model only received the piece with the rule. It answers "yes, 13", cites the right section, and it is wrong. On the right it received both pieces. Nothing in the left answer looks strange, so no user will report it. This is why cutting deserves an act of its own.

### 2.52 · Too small, too big
Type: diagram
Screen: fig:sizes · Cover the rest of the page and read the piece alone. Do you understand it?
Notes: The left piece is a real sentence from our rules. Which semester? Nobody knows, because the title stayed behind. The right one has six topics, so its position on the map is somewhere between all of them, and you pay for all of it. People ask for the best number of tokens. It depends on how your documents are written. A common starting point is 200 to 500, and then you print five pieces and give them to someone who has not seen the page.

### 2.53 · Overlap: say it twice
Type: worked
Screen: A text of 1,000 characters, pieces of 300, overlap of 50 · A new piece starts every 300 − 50 = 250 characters: at 0, 250, 500 and 750 · Without overlap: 0, 300, 600 and 900, also 4 pieces · Stored: 300 + 300 + 300 + 250 = 1,150 characters, 15% more · A sentence of up to 50 characters on a border is now whole in one of the two
Notes: Overlap means that the end of one piece is repeated at the start of the next. It heals small cuts. Look at the limit in the last line: our exceptions are longer than 100 characters, so an overlap of 50 does not save them. Overlap is a bandage for text without headings. If you have headings, cut there.

### 2.54 · Cut where the author cut
Type: code
Screen: `head, body = text.split("---", 2)[1:]` file facts, then text · `parts = body.split("\n## ")[1:]` one part for each rule · `for part in parts:` · `    first_line, rest = part.strip().split("\n", 1)` · Our 17 files give 43 pieces.
Notes: This is the cutting code of Lab 2A, and you will write the second line. The person who wrote the rules already decided where one ends and the next begins. A heading, a numbered article, a question in an FAQ: those are the best scissors. For our 17 files this gives 43 pieces with about 20 words each. They are short because the rules are short.

### 2.55 · A passport for each piece
Type: code
Screen: `{"id": "load-registrar.1",` so that an answer can name it · `"title": "Minimum credit hours",` the best words for the search · `"text": "Every undergraduate must register ...",` · `"source": "https://registrar.kfupm.edu.sa/faq/...",` so that a student can check · `"retrieved": "2026-12-26",` when somebody last read the page · `"outdated": false}` keep an eye on this one · Everything except the text is there for the day something goes wrong.
Notes: Cover the lines one at a time and ask what breaks without each. Without the id, the model cannot say where it read this. Without the title, the search loses the best words. Without the source, a student cannot check. Without the date, nobody knows that the page is two years old. The last line looks boring now. In Act 7 we will need it.

### 2.56 · Quick check: bad pieces
Type: quiz
Screen: "In this case the fee is not returned." What is missing? · "15 | 7 | yes" · A 12-page piece about parking, housing and sports · Your own project: who wrote the documents, and where would you cut?
Notes: Which case, and which fee: the piece starts too late. The column names. One position for three topics, and you pay for 12 pages. For the last one, let each team answer, and listen for "we have no documents". They need another idea or they need to write ten rules tonight, which is fine for a project.

## Act 5 · Finding the right piece

### 2.57 · Finding the right piece
Type: section
Screen: 05 · Finding the right piece · 43 rules, one question, four places in the prompt
Notes: The question is "what is the minimum number of credits I must register?". We know the right section, load-registrar.1. Now build a search that finds it, first the way a computer did it in 1990 and then the way it is done today.

### 2.58 · Count the shared words
Type: diagram
Screen: fig:shared · The waitlist rule wins 6 to 3, with the help of "is", "the" and "of"
Notes: The simplest search: how many words of the question are also in the rule? Count them together on the slide. The waitlist rule has six, and at least three of them mean nothing. Our rule has only three, but they are the ones that matter. So the wrong rule comes first. In Lab 2A you write this count yourself and get the same wrong winner.

### 2.59 · A rare word is worth more
Type: worked
Screen: "the" is in 31 of our 43 rules, so it helps little: 0.33 points · "register" is in 2 of them: 2.87 points · "minimum" is in 4 of them: 2.28 points · A long rule also gets less for each word, or the longest one would always win · Now our rule is second, 8.08 against 8.18 for the waitlist rule
Notes: This idea with a few more details is called BM25. It is over thirty years old, and it still runs inside most search boxes you use. The points come from how rare a word is, the formula is in the lab for those who like it. It moved our rule from nowhere to second place. Close, but the first place still talks about waiting lists.

### 2.60 · Where word search is blind
Type: table
Screen: The student wrote · The rule says · Shared words that matter | I missed 25% of my classes without an excuse · unexcused absences ... receives the grade DN · none | Can I change my major twice? · at most two changes are allowed · none, "changes" is another word | متى آخر موعد أعترض على درجتي؟ · objection to a grade, by the end of week four · none, different alphabets | The result · 16 of 20 questions find their rule in the first three · 4 do not
Notes: These are three of the four questions it missed in Lab 2A. The fourth is also in Arabic. To a word search, "twice" and "two" have nothing in common, and "change" and "changes" are different strings. You can add lists of synonyms by hand, and people did that for twenty years. Then a better idea came.

### 2.61 · Give every text a position
Type: diagram
Screen: fig:positions · Near means "used in a similar way" · This map has two directions, the real one has 3,072
Notes: Imagine a map where every sentence has a place, and sentences about the same thing stand near each other. "Drop out of a class" and "withdrawing from a course" share no important word, but they stand together. The library is far away. To search, put the question on the map and look at its neighbours. A model that turns a text into such a position is called an embedding model.

### 2.62 · What an embedding is
Type: definition
Screen: Embedding · A list of numbers that gives the position of a text. Texts that are used in similar ways get similar lists. · Ours have 3,072 numbers: [0.009, −0.002, −0.003, −0.034, 0.021, ...]
Notes: These are the first five numbers of "Can I drop out of a class?" from our own run. Nobody can read them, and no single number stands for "registration". Only the distance between two lists is useful. The embedding model learned from huge amounts of text to give similar lists to texts that belong together. It is a separate model, and it costs much less than the one that writes.

### 2.63 · Walk on the map
Type: live
Screen: visuals/meaning-map.html · Choose a question, then switch between words and meaning
Notes: The small dots are our 43 rules, coloured by topic. Choose "Can I change my major twice?" and look at the lines to the three nearest rules. Switch to words and see where the lines go. Then take the Arabic question. The map is flattened from 3,072 directions to two, so sometimes a line goes to a dot that does not look near. The lines are right, and the flat map is the one that lies a little.

### 2.64 · Near, in numbers
Type: worked
Screen: Two arrows, a = [3, 4] and b = [4, 3] · Multiply pair by pair and add: 3 × 4 + 4 × 3 = 24 · Length of each: √(3² + 4²) = 5 · Divide: 24 ÷ (5 × 5) = 0.96 · Same direction gives 1, a right angle gives 0
Notes: This is cosine similarity, and it is the only formula you need today. Draw the two arrows on the board, they almost lie on each other, and 0.96 says so. Then try [3, 4] and [−4, 3] together: the sum is 0, they stand at a right angle. With 3,072 numbers nothing changes except that the computer does the adding. We ignore the length, because a long text about grades and a short one should still be neighbours.

### 2.65 · The same thing in Python
Type: code
Screen: `def cosine(x, y):` · `    dot = sum(a * b for a, b in zip(x, y))` 24 · `    length_x = math.sqrt(sum(a * a for a in x))` 5 · `    length_y = math.sqrt(sum(b * b for b in y))` 5 · `    return dot / (length_x * length_y)` · `cosine([3, 4], [4, 3])` 0.96 · The same four lines work for 3,072 numbers.
Notes: Four lines and you have the heart of a search engine for meaning. In the lab you write the last line. Point at zip: it walks through both lists together, so 3 meets 4 and 4 meets 3. Everything else you will hear today, vector database, vector index, nearest neighbours, is about doing this fast when there are millions of texts.

### 2.66 · Real pairs, real numbers
Type: diagram
Screen: fig:pairs · All measured with the model of Lab 2A · Even two unrelated sentences get about 0.5
Notes: Read them from the top. The second one crosses two languages. The last one is about a library, and it still gets 0.51. Beginners expect 0 for "nothing in common", and with these models that never happens. So a score of 0.6 means nothing alone. You compare scores with each other, and you learn the scale of your own model.

### 2.67 · Near is about the topic, not the truth
Type: diagram
Screen: fig:opposites · To the search these are almost the same text
Notes: Cover the numbers and let them guess. "You may enter" and "you may not enter" get 0.88, more than two honest synonyms on the last slide. 12 and 13 get 0.94. The search knows that both are about the minimum load. It cannot see that one of them is wrong. So search brings candidates, and something else has to decide which one is valid.

### 2.68 · Arabic question, English rules
Type: diagram
Screen: fig:arabic · No translation step · Both Arabic questions in our test found their rule. Two is a small test
Notes: The student asks when the last date is to object to a grade. The rules are in English. The right rule comes first with 0.75, and the second one is far behind with 0.64. It works because the embedding model learned many languages on one map. But test it with the Arabic your users write. "ابغى", "kam sa3a" and spelling mistakes are not in a textbook, and we only had two questions.

### 2.69 · Lab 2A: build the search
Type: activity
Screen: Lab 2A · Cut 17 files into 43 rules · Search by words, then by meaning · Write the cosine line · Measure both on 20 questions · Merge them and measure again
Notes: Start it here if it is before lunch, and let them do the first two parts. The rest of Act 5 and Act 6 come after, and then they finish parts three to five. The lab needs only about five requests, so nobody will hit the limit. If somebody changes the cutting line and everything breaks, tell them to run again from that cell.

### 2.70 · 16 against 20
Type: diagram
Screen: fig:sixteen-twenty · 20 real questions, the right rule in the first three places · Same rules, same questions, another way to search
Notes: Each square is one question. Word search missed four, and you know them from a few slides ago. Meaning search found all twenty. Say how small this test is: twenty questions, written by us, about 43 rules. It is enough to choose for this week. It is not enough to say that meaning always wins, and the next slide shows where it does not.

### 2.71 · Where meaning is weak
Type: diagram
Screen: fig:orders · 100 orders, 20 questions like "where is my order 48650" · Meaning search: right order first in 19 of 20
Notes: We made a list of 100 orders with numbers between 48000 and 49000 and asked for 20 of them. Meaning search got 19. That sounds good, until you are the customer number 20 and read about somebody else's lamp. To an embedding, 48650 and 48654 are nearly the same thing. For codes, names, numbers and error messages, exact words must win. For order numbers use neither: ask the database.

### 2.72 · Use both and merge
Type: diagram
Screen: fig:hybrid · Two lists, two kinds of scores that cannot be added
Notes: Hybrid search means asking both and joining the lists. The problem is on the slide: word search says 8.18 and meaning search says 0.81. Those are different scales, so adding them is like adding metres and kilograms. The way out is to forget the scores and look only at the places: first, second, third.

### 2.73 · Merge by place, not by score
Type: worked
Screen: Every place gives 1 ÷ (60 + place) points · Rule A is first in one list and fourth in the other: 1/61 + 1/64 = 0.0164 + 0.0156 = 0.0320 · Rule B is second in both: 1/62 + 1/62 = 0.0161 + 0.0161 = 0.0323 · B wins, although it was never first · Missing in a list gives 0 points from that list
Notes: This is called reciprocal rank fusion, RRF. The 60 is a number people tried in 2009 and kept, it makes the first places less extreme. Let them calculate rule C, first in one list and missing in the other: 0.0164, about half. So a rule that both searches like a little beats a rule that only one of them loves. In the lab this is three lines.

### 2.74 · Watch two lists become one
Type: live
Screen: visuals/rank-merge.html · Choose a question and see which rule wins
Notes: These are the real lists from Lab 2A. Start with "minimum number of credits": the waitlist rule is first by words and nowhere by meaning, and our rule is second and first. Press merge and follow the green one. Then choose "I missed 25%". The word list is full of nonsense there, and the nonsense pushes the right rule down. That is the next slide.

### 2.75 · On our questions, merging lost
Type: diagram
Screen: fig:merge-worse · 20 alone, 19 after merging · The word list was guessing, and the merge gave its guesses a vote
Notes: Every article tells you that hybrid search is better, and we expected that too. We measured it, and it lost one question and its average place got worse. When one list has nothing good, its first places are random, and RRF cannot know that. With product codes in the questions the result would turn around. So this slide does not say "never merge". It says measure it on your own questions before you believe an article, or me.

### 2.76 · A second, slower look
Type: diagram
Screen: fig:rerank · Fast search for 20 candidates, careful reading for the best 4
Notes: The embedding of a rule was made last night, without knowing the question. A reranker reads the question and the rule together, so it sees details like "may not". It is better and much slower, so you only give it 20 candidates and not the whole pile. There are special small models for this, and a normal model can do it too. In the last part of Lab 2A you try it: the rule for graduating students moves from second to first place, and an old one moves down.

### 2.77 · It ordered a rule that does not exist
Type: diagram
Screen: fig:ghost · We asked for the eight ids in a better order
Notes: Real output from one of our runs of Lab 2A. There is no load-bulletin.9, the file ends at 6. In the next run it did not invent an id, but it gave load-bulletin.5 twice. The model was asked to sort a list and it added something that looks like it belongs there. Code that opens the section by this id crashes, or worse, somebody writes "if not found, skip" and never learns about it. Any time a model returns ids, compare them with the ids you sent.

### 2.78 · "And if I am on probation?"
Type: diagram
Screen: fig:rewrite · The search only sees the last message, so make the message complete
Notes: In a chat, people speak in halves. "And in summer?" means nothing to a search engine. So before searching, a quick call to the model turns the last message into a full question, using the conversation. On the slide the right rule moves from second to first place. The price is one extra call for each message, about half a second. Print the rewritten question while you develop, because when the rewriting is wrong, everything after it is wrong too.

### 2.79 · Do you need a vector database?
Type: worked
Screen: Our rules: 43 × 3,072 = 132,096 multiplications for a question. A Python list is enough · 10,000 pieces: about 31 million. Still fine with NumPy, in memory · 5 million pieces, changing every hour, with permissions: now you want a database · PostgreSQL has an extension for vectors, so you may already own one
Notes: Students arrive with a list of vector databases they read about and ask which one to learn. For the project, none: a list in memory. A database starts to help when the pieces do not fit in memory, change often, or must be filtered by who is asking. The extension for PostgreSQL is called pgvector. Look at what your company already runs before you add something new. (cut first)

### 2.80 · Quick check: words or meaning?
Type: quiz
Screen: The user types an error code: 0x80070005 · The user writes that the phone gets hot when it is charging · Contracts that Al-Harbi signed in 2023 · Two scores for one rule: 8.2 from words, 0.79 from meaning. Which is higher?
Notes: Words, the code must match exactly. Meaning, the manual says "temperature rises". Neither alone: the name and the year are fields to filter on, and that is a normal database query. The last one cannot be answered, they are different scales. If someone starts to calculate, go back to the slide about places.

## Act 6 · Is the search any good?

### 2.81 · Is the search any good?
Type: section
Screen: 06 · Is the search any good? · Measure it alone, before the model writes a word
Notes: When the assistant gives a wrong answer, people start changing the prompt. First find out which half failed. That is what the next picture is for.

### 2.82 · Two places to fail
Type: diagram
Screen: fig:two-fails · If the right rule never arrived, no prompt can save the answer
Notes: Go through the four boxes. Found and written well, fine. Found but written badly, work on the prompt. Not found and an honest "I don't know", work on the search, and be glad about the honest sentence. Not found and a confident answer is the box that gets companies in the newspaper. Our test in this act only looks at the first question, was it found?

### 2.83 · A test question for a search
Type: code
Screen: `{"question": "Can I change my major twice?",` · `"sources": ["change-major.2"],` the section that answers it · `"expect": "answer"}` · `{"question": "How much is the parking fine?",` · `"sources": [],` nothing we have answers it · `"expect": "abstain"}` so it must say so · No model is needed to check the search. It takes a second and costs nothing.
Notes: A question, and the id of the section that answers it. No model is needed to check it, so this test is free and takes a second. Look at the second one. It has no answer in our rules, and that is on purpose, because users will ask it. "Abstain" means the right reaction is to say so. We wrote 26 of these, 20 with an answer and 6 without.

### 2.84 · In the first three, yes or no
Type: worked
Screen: Four questions, and the place where the right rule appeared: 1, 3, missing, 2 · In the first three? Yes, yes, no, yes · 3 of 4 = 75%. This is hit@3 · With hit@1 the same search gets 1 of 4 = 25%
Notes: We say "hit at three". The 3 is the number of pieces you plan to send to the model. If you send four, measure hit@4, because the fifth place does not exist for the model. The last line shows how much the number depends on that choice. When somebody tells you their search is 95% good, ask "at what?".

### 2.85 · How high on the list?
Type: worked
Screen: The same places: 1, 3, missing, 2 · Points: 1 ÷ 1 = 1, 1 ÷ 3 = 0.33, missing = 0, 1 ÷ 2 = 0.5 · Average: (1 + 0.33 + 0 + 0.5) ÷ 4 = 0.46 · This is MRR. Always first gives 1.0, always second gives 0.5
Notes: MRR stands for mean reciprocal rank, which only means the average of one divided by the place. Why a second number? Two searches can both have 100% hit@3, and one of them puts the right rule first while the other always puts it third. If you send four pieces, hit@4 matters more. If you show one result to a user, MRR does.

### 2.86 · Our scoreboard
Type: diagram
Screen: fig:scoreboard · The right rule in the first three, for the same 20 questions
Notes: This is Lab 2A in four lines, and your own numbers should be the same, because the vectors of the rules are saved. If yours are different, find out why before going on. Ask the room which one they would use on Monday morning. The answer is meaning, on this data, today. The table is also a good example of a slide for your presentation on Thursday. MRR for the first line is missing because we did not measure it.

### 2.87 · Read every miss
Type: table
Screen: It missed · Because · Repair | "missed 25% of my classes" · the rule says "unexcused absence" · search by meaning | "major twice" · the answer is one line, "at most two changes" · put the title in the piece | two Arabic questions · no shared letters · embeddings that know Arabic | "25%" again, after merging · the word list was guessing · do not merge, or give words less weight
Notes: Four misses are little enough to read, so read them. The number says how often it fails, and only reading says why. Notice that each repair is different, and none of them is "a better model". In your project, keep a list like this from the first day. It is also what you will be asked about in the presentation. (cut first)
### 2.88 · 20 of 20, and still a problem
Type: diagram
Screen: fig:perfect-cut · We cut the same rules every 300 characters, in the middle of words · The search still scores 20 of 20
Notes: This was a surprise for us. We destroyed the headings, cut the text every 300 characters, and the search was still perfect. But look at the piece that it found. The exception is cut in the middle of the word "council". The number asks "was the right piece found?". It never asks "was the piece any good?". So after every change, run the number, and then read ten pieces yourself.

### 2.89 · Write twenty questions tonight
Type: list
Screen: Take them from real people. Your own words match your own documents too well · Mix easy, badly written and Arabic · Add at least five that your documents cannot answer · Write down the id of the right section before you run the search · Keep them in a file and never change the question to make it pass
Notes: This is homework for the project teams. The first line is the most important. If you write the rules and the questions, you use the same words in both and the search looks brilliant. Ask a cousin, a colleague, a classmate. The fourth line keeps you honest: if you look at the result first, every result looks reasonable.

### 2.90 · Quick check: read the numbers
Type: quiz
Screen: Places 1, 1, 5, 2, missing. What is hit@3? · And the MRR? · Search A: hit@3 90%, MRR 0.5. Search B: hit@3 85%, MRR 0.8. You send 3 pieces to a model. Which one? · All 30 of your questions pass. What do you do next?
Notes: 3 of 5, so 60%. 1 + 1 + 0.2 + 0.5 + 0 is 2.7, divided by 5 is 0.54. Search A, because the model reads all three pieces, although a difference of 5 points on a small test can be luck. For the last one: write harder questions, and read the pieces.

## Act 7 · Answers you can trust

### 2.91 · Answers you can trust
Type: section
Screen: 07 · Answers you can trust · The right rule is in the window. Now write from it, and nothing else
Notes: The search works. Four rules arrive. There are still three ways to go wrong: the model adds something from memory, it cites a rule that does not exist, or it answers although none of the four rules fits.

### 2.92 · The prompt that ties it down
Type: diagram
Screen: fig:grounded · Everything the model needs to cite is in front of it
Notes: This is the real prompt of Lab 2B. Read the marked parts with them. "Use only the sections" closes the door to its memory. The ids in brackets are there so that it can name them. "If the sections do not contain the answer" gives it a way out, the same trick as `other` yesterday. And the reply comes back in the form from Lab 1B, with three fields: found, answer, citations.

### 2.93 · The same questions, tied down
Type: table
Screen: Question · Without the prompt · With four sections and the prompt | Library on Friday? · "closes at 9:00 PM" · found = false | Parking fine? · "50 to 300 Saudi Riyals" · found = false | Student allowance? · "1,000 SAR for Saudi students" · found = false | Minimum load? · 12 · 13, from load-registrar.1
Notes: The left column is what we saw this morning. In the right column the model received four rules that do not answer the question, and it said so. Point at the last row too: the answer is now right, and it carries a source. One warning. For the last row we already removed the old rule from the pile. What happens if we do not is the end of this act.

### 2.94 · A citation is a claim
Type: diagram
Screen: fig:claim · The model writes a source the same way it writes everything else
Notes: People relax when they see a source. But the model produces the id token by token, like any other text, so it can be wrong like any other text. There are lawyers in several countries who gave a court cases that a chatbot had invented. A citation only helps if someone checks it. Two of the checks are easy for code, and one needs a reader.

### 2.95 · Let code check it
Type: code
Screen: `sent = {s["id"] for s in sections}` what we really sent · `cited = [c.strip("[] ") for c in a.citations]` it once wrote "[incomplete.1]" · `bad = [c for c in cited if c not in sent]` · `if bad or not cited:` · `    return SORRY` · An answer without a checked source never reaches the student.
Notes: Compare with what we sent in this request, not with the whole rule book. A rule that exists but was not in the window cannot be where the answer came from. The second line has a story: in one of our 26 test answers the model wrote the id with its brackets, and the check threw away a perfect answer. That is why you test the checks too. You write the third line in the lab.

### 2.96 · The source exists and says something else
Type: diagram
Screen: fig:half-support · The id is real, so the code is happy · A person has to read both, at least for a sample
Notes: You know this answer from the cut piece in Act 4: the student graduates with 6 credits left. The source exists, it was in the window, and it says exactly what the answer says. It still does not answer this student. No simple check finds that. So put the text of the rule beside the answer, where the student can read it. On Wednesday we use a second model to look for this kind of mistake, and we count how often it is right.

### 2.97 · Two chances to say "I don't know"
Type: diagram
Screen: fig:two-gates · The first gate is free, the second one costs a call
Notes: Follow three questions through the picture. The parking fine stops at the first gate, because no rule comes near it: the best score is 0.60. The cat question passes, since it talks about the dorm and the GPA and that sounds like our rules. Then the model reads the four sections and finds nothing about cats. The third question passes both. The first gate also saves the money for a call.

### 2.98 · Where would you put the line?
Type: live
Screen: visuals/refuse-line.html · Drag the line and count both kinds of mistakes
Notes: Each dot is one of our 26 real questions, at the height of its best search score. Coral dots have no rule. Drag the line to 0.63 and both counts are zero, which looks wonderful. Then point at how narrow the gap is, 0.61 to 0.65. One new question will land in it. The Arabic question about coop is the lowest green dot, so a strict line hurts exactly the students who write in Arabic.

### 2.99 · Two mistakes with two prices
Type: diagram
Screen: fig:two-prices · Where does your project stand on this line?
Notes: You cannot push both mistakes to zero, so you choose which one you prefer. Let each team put their project on the line and say why, one sentence each. Our adviser stands left of the middle: a wrong rule can cost a semester, and the registrar is a short walk away. When you prefer refusing, make the refusal useful. That is the next slide. (cut first)

### 2.100 · Sorry, but useful
Type: diagram
Screen: fig:sorry · All three refuse · Only one of them helps
Notes: The third one comes from an extra task in Lab 2B. The code takes the titles of the nearest rules, even though they were not near enough, and shows them. Nothing is invented, because titles come from our data. The student sees what the assistant knows about and can ask again in better words. (cut first)
### 2.101 · A perfect citation for an old rule
Type: diagram
Screen: fig:old-perfect · Every check we built says yes
Notes: Now the trap from this morning. Go down the list of checks with them: a rule was found, the score is high, the source exists, it was in the window, the text supports the answer. All true. And the answer is wrong, because the rule changed. The model did its job and so did our code. An old page is worse than a missing page, since a missing page at least gives you "I don't know".

### 2.102 · A better prompt does not save it
Type: worked
Screen: 3 sections in the window, only the old rule is there: it says 12 · 6 sections, both rules are there: it says 12, and also 13 · Asked five times with both rules: both numbers, five times · Old rules removed from the pile: 13, and only 13
Notes: Somebody always suggests adding "use the newest rule" to the prompt. But the model has to know which one is newest, and in the first case the new rule is not even there. Look at the first two lines again. The student sees 12, or sees both, depending on whether we send three sections or six, and nobody chose three or six for that reason. The last line is the repair, and it happens before the prompt.

### 2.103 · Repair the data
Type: code
Screen: `outdated_sections: [load-bulletin.1, load-bulletin.5]` a person wrote this in the file · `replaced_by: [load-registrar.1, overload-registrar.1]` · `sections = [s for s in everything` · `            if not s["outdated"]]` · Two marks and one line of code. After that, all our test questions about the load were right.
Notes: A person marked two of our 43 sections as old, and one line of code leaves them out. That took a minute and it repaired something no prompt could. We keep the old sections in the file instead of deleting them, so that we can explain to a student why their friend was told 12 last year. You write the filter in the lab.

### 2.104 · Who tells you that a rule changed?
Type: list
Screen: Each source has an owner with a name, not "the website" · Each piece has the date when someone last read the page · A program compares the page every week and tells the owner if it changed. It does not update the rule by itself · Two rules with the same title and different numbers: a person looks at them · Old questions are asked again after every change
Notes: Most demos have no answer to this, because on the day of the demo every page is fresh. Half a year later nobody has touched them, since nobody was given the job. When you plan a real project, ask for the owner before you ask for the documents. If nobody wants to be the owner, the assistant will be wrong by summer. (cut first)

### 2.105 · Two valid rules that disagree
Type: diagram
Screen: fig:disagree · Both pages are current · Our first version showed only one of them
Notes: This one is real and we found it while preparing the course. One page counts the GPA of your last 28 credit hours, the other counts your whole GPA. For most students the result is the same. For someone who had a bad first year it is not. Our assistant first quoted only one. With one more sentence in the prompt it names both and sends the student to the registrar. It is not the job of a chatbot to decide which office is right.

### 2.106 · All of it together
Type: diagram
Screen: fig:pipeline · On our 26 questions: 26 right in one run, 25 in the next
Notes: Walk through it one last time with "and if I am on probation?". Rewrite, search, first gate, prompt, model, check of the sources, answer. In the second run it refused the Arabic question about coop, although the right rule was in the window. The same code, one night. So one good run proves little, and that is where Wednesday starts.

### 2.107 · Lab 2B: answers with a source
Type: activity
Screen: Lab 2B · Write the prompt with the four sections · Catch a source that does not exist · See the old rule win, then repair the data · Choose the line for "I don't know" · Talk to your assistant: three questions in a row
Notes: Allow the full block. Part 3 is the moment to watch: they see 12 with a perfect citation, and many will think their code is broken. It is not, and that is the lesson. The last part puts memory, rewriting and search together. Students who finish early do the extra task with the two rules that disagree.

### 2.108 · Quick check: which part is broken?
Type: quiz
Screen: The right rule is in place 6, and you send 4 · The right rule was sent, and the answer adds "usually within 3 days", which is in no rule · The source is real and from 2019 · It refuses every second question in Arabic
Notes: The search, or send more pieces. The writing: tighten the prompt, and check numbers in the answer against the text. The data, nobody marks old pages. The line for refusing is too high for Arabic, so look at the scores of the Arabic questions alone.

## Close

### 2.109 · Today, with the example for each
Type: table
Screen: What we learned · The example | A confident number can be an old one · 12, ten times out of ten | What you leave out matters too · the rule without its exception | Memory is your code's job · 611 tokens to ask one short question | Search by meaning finds what words miss · 16 of 20, then 20 of 20 | A source is worth something only after a check · load-bulletin.9 | Old pages are repaired in the data · 13, and only 13
Notes: Cover the right column and ask for the examples. If they remember the examples, they have the lessons. Then open slide 2.05 again and ask for hands on each line.

### 2.110 · Before you go
Type: quiz
Screen: A 5-page policy that changes once a year: paste, search or train? · 8 turns, 300 new tokens each. How many are sent? · hit@3 for the places 2, 4, 1, 1? · The answer has a real source. What can still be wrong? Name two things
Notes: Paste. 300 times 36 is 10,800. 3 of 4, 75%. The source can be old, the source can leave out the exception, or the answer can say more than the source. Let them write the answers on paper first, two minutes, and collect one from each table.

### 2.111 · Tonight
Type: list
Screen: Finish Lab 2B if you are not done, the solved version is on the site · Project: collect the documents your assistant needs, ten short ones are enough · Write 20 questions for it, five without an answer · Read one of your documents and mark a rule and its exception
Notes: The second line is the important one for teams. If they cannot get real documents, they write ten short ones tonight, and say so in the presentation. No private or company data without permission. Teams without an idea stay five minutes and we choose one together.

### 2.112 · Tomorrow's problem
Type: diagram
Screen: fig:tomorrow2 · One line told it who it is · Nothing was registered. It cannot do that
Notes: Let them read it and wait for the laugh. This is a real reply, and it said the same thing four times out of four. The only instruction was one line: you are the assistant of the registration desk. Without that line it says that it cannot register anyone. It has no connection to any system in either case. It wrote the sentence that a helpful clerk would write. A student who believes this loses the seat. Tomorrow we give it real hands, and we make sure it cannot say "done" when nothing was done.

Total slides: 112
