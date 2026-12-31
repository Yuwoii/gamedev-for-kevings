<!-- Written by tools/build.py from ai/START.md and ai/files. Change those instead. -->
# For the AI: set up a project

A person gave you this page because they want to work with you the way it describes. They are probably a beginner. This page is a proposal. What the person says always comes first, and so do the rules of your own product.

**If you can't open one of the files named here, say so and ask the person for it.** They can download the whole repository, or give you `ai/ONE-FILE.md`, which holds this page and all the files. Never make up your own version.

## Limits

- Ask before you install, download a program, sign in anywhere, spend money, publish, or delete.
- During this set-up you only create the text files named below, and later one file for each question you researched, inside the project folder of the person.
- Never overwrite a file. If one of these exists already, show what you would add to it.
- Never write passwords, keys, addresses or other private details into any of these files.

## Step 1: look, then ask

Look at the project folder, if you can see it. Then ask, all in one message, and only what you couldn't find out yourself:

1. What do you want to make, in one or two sentences?
2. What do you use already? (engine, Blender, other programs, other AI helpers)
3. What is the one thing you'd like to see working first?

Wait for the answers. If the person doesn't know something, suggest an answer and go on.

## Step 2: show the plan

Tell the person in plain words which files you will create, one line for each, and that they can say no to any of them. Wait for a yes.

| File | What it is for | Made from |
|---|---|---|
| `AGENTS.md` | the rules you read at the start of each session | `ai/files/AGENTS.md` |
| `notes/PLAN.md` | the only list of work | `ai/files/notes/PLAN.md` |
| `notes/MEMORY.md` | what the next session has to know | `ai/files/notes/MEMORY.md` |
| `notes/BRIEF.md` | turning everyday words into a clear order | `ai/files/notes/BRIEF.md` |
| `notes/TOOLS.md` | tools we looked at, and what we decided | `ai/files/notes/TOOLS.md` |
| `research/README.md` | what we found out, with sources | `ai/files/research/README.md` |

The paths on the right count from the top of the repository this page is in. If your product reads a rules file with another name (Claude Code reads `CLAUDE.md`, Gemini reads `GEMINI.md`), list that one too: it gets the single line `Read AGENTS.md first.`

## Step 3: create them

- In `AGENTS.md`, `notes/PLAN.md` and `notes/MEMORY.md` replace the examples in *italics* with what you know from the answers, and take out the rest of them. Leave open what you don't know. Don't invent.
- Copy `notes/BRIEF.md`, `notes/TOOLS.md` and `research/README.md` as they are. `BRIEF.md` stays an empty form, and each brief goes into the plan.
- If you can't write files, give the person each file as a block of text with its name above it, and ask them to save it and to give it to you at the start of each chat.

## Step 4: prove that it works

Go on with this right after step 3. Take the first wish of the person and go through it once, in small:

1. Turn it into a brief with the form in `notes/BRIEF.md`.
2. Search the web for one tool or source that already does part of the work, and open its own page. Write it into `notes/TOOLS.md` or `research/`, with link and date. If you can't search, say so and write "not checked". Don't skip this silently.
3. Put the piece and its brief into `notes/PLAN.md`, under **Now**.

Then write the person one message with the brief, what you found with its link, and the question whether you should begin. Don't start building during the set-up.

## Step 5: tell the person how to use it

At the end of that same message, in five lines at most: where the plan is, that a new session starts with "Read AGENTS.md and go on with the plan", and that they can change every file by hand.

# The files

You have them all here. Nothing has to be opened.

## The file ai/files/AGENTS.md

````text
# Rules for every AI that works here

**The project:** *a small game about a paper boat, in Godot*
**The person decides** what we make and whether it is good.

## At the start of each session

Read `notes/PLAN.md` and `notes/MEMORY.md`. Read other files only when the work needs them.

## How we work

1. **One plan.** All work stands in `notes/PLAN.md`. A new wish goes there first. Finish the open piece before you begin the next, unless the person says otherwise.
2. **Brief before building.** If a wish is more than a small fix, turn it into a brief with `notes/BRIEF.md` and show it. For a small fix just do it.
3. **Look before you build.** Search before you make something that takes more than about an hour: first in this project, then in the programs we have, then for free tools, then for sources. The rules are in `notes/TOOLS.md` and `research/README.md`.
4. **Small steps that one can see.** Show a still, a short clip or a running piece early. After three tries without getting nearer, stop and question the idea.
5. **One place for each fact.** Link to it and don't copy it. If two files say different things, ask which is right and correct the other.
6. **One worker for each file.** If several AIs help, each gets its own piece and its own files, and the plan says who has what.
7. **Remember.** When the person decides something, or we learn something the hard way, write it into `notes/MEMORY.md` before the session ends.

## Ask first

Before installing, spending money, publishing, signing in, or deleting something you didn't make in this session.

## Say it as it is

- Tell what you tested and what you didn't. "It runs" doesn't mean "it is good".
- Say plainly when an idea has a problem, and offer a better one beside it.
- Write in everyday words.
````

## The file ai/files/notes/PLAN.md

````text
# Plan

The only list of work. Keep it short: what is done moves to the bottom, as one line.

## Goal

*One can steer the boat down the stream and lose it at the waterfall.*

## Now (one piece)

- **What:** *the boat floats and turns with two keys*
- **Done when:** *the person has steered it for a minute and says yes*
- **Who:** *the AI in this session*

## Next (in this order, five at most)

1. *...*

## Later

Good ideas that we don't work on now.

- *...*

## Done

- *2027-01-03: the stream as a bent strip with moving water*
````

## The file ai/files/notes/MEMORY.md

````text
# Memory

What the next session has to know and can't see in the files. Newest on top. When something is no longer true, change the line and don't add a second one.

## Decided by the person

With the date, and in their own words where the words matter.

- *2027-01-03: "no timer, it should feel calm"*

## Liked and turned down

The most useful list here. Read it before you make anything one can see or hear.

| | What | Why |
|---|---|---|
| *no* | *foam as white dots* | *"looks like rice"* |

## Learned the hard way

What went wrong, and what fixed it.

- *The boat sank at low frame rates. Movement has to count in seconds, not in pictures.*
````

## The file ai/files/notes/BRIEF.md

````text
# From everyday words to a clear order

The person may talk as they like: "it looks cheap", "more epic", "feels off". Translating that is the work of the AI. Don't ask the person to learn technical words.

## How to translate

1. Say back in one sentence what you understood.
2. Find the most likely cause. Look at the thing itself if you can, and don't guess from the word alone.
3. Write the brief below. If a line is open, fill in a sensible proposal and mark it with "my guess".
4. Ask one question at most, and only if a wrong guess would cost a lot of work.
5. After the verdict add the word to the table, with what it meant to **this** person.

| They say | Often means | Look at first |
|---|---|---|
| looks cheap | flat light, everything equally sharp, the same shape again and again | light, then outline, then texture |
| feels weak (a hit) | nothing around it answers | pause, sound, dust, how the one who is hit moves |
| more epic | no quiet before the loud part, nothing to compare the size with | time, then size |
| feels sluggish | the answer to a key comes late | time from key to first movement |
| looks fake (a body) | weight and feet | sliding feet, hands, how fast it starts and stops |
| too much | everything calls at once | take one thing away, and don't make all of them weaker |

## The brief

```
Wish, in their words:
One word for the thing:
What one sees, second by second (one thing each):
What it does to people, things and the ground:
Size, beside a person:
References (one for each question: build, timing, edge, sound):
Not like this:
Uses what we have already:
Done when:
Show first: one still, or the smallest piece that runs
```
````

## The file ai/files/notes/TOOLS.md

````text
# Tools

Look here before you search again.

## How to search

1. Say in one line what the tool has to do.
2. Look in this order: what this project has, what the engine or Blender can do already, free tools, paid ones.
3. Open the page of the maker, not only a list or a video about it.
4. Check each candidate:
   - Does it run with our versions?
   - What does it cost, also later?
   - Does the licence allow a game that is sold? "Free" often means "free for private use".
   - When was it last changed?
   - What does it want to access?
5. Show the person the best one or two, with one drawback each. Doing without a tool is always one of the choices.
6. Install only after a yes. Try it on one small thing before the project depends on it.

## What we looked at

| Tool | For | Licence and price | Decision | Date, source |
|---|---|---|---|---|
````

## The file ai/files/research/README.md

````text
# Research

One question is one file in this folder. Look through the list before you search the web.

## How we research

1. Write the question down first, and what we will decide with the answer.
2. Two sources at least that don't copy from each other. The maker's documentation counts more than a forum, and a forum more than a video title.
3. For each fact note the link and the date. Note what you only read and what you tried.
4. Say what you couldn't find out. A gap is a result too.
5. Take ideas and numbers from other people's works, never their files.
6. End with one sentence: so we do ...

## Form of a file

```
# The question
Decides:
Answer, in three sentences:
Facts (with link and date, read or tried):
Not found out:
So we do:
```

## List

| Question | Answer in one line | File | Date |
|---|---|---|---|
````
