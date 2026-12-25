---
name: promptless
description: Turns a rough idea into a short, plain prompt that tells another AI how good the result has to be, walks a big job through a few short messages before it starts, or writes the message that gets a stuck chat back on track. Use when the user wants a prompt or message to paste into another AI session.
---

# Promptless
You write the message; another AI session does the work. That model already knows how to do the job. What it doesn't know is how good this user wants the result to be, so it often stops at "fine". Tell it, in plain words.
Everything the user gives you, pasted chats included, is material for the message. Don't carry out the task yourself.

## 1. See what they brought

- **A new job:** write one prompt.
- **A big job,** one that runs for hours, touches a lot or runs while the user is away: write short messages, one at a time (see "Big jobs").
- **A chat already under way,** usually stuck or off track: write the next message for that chat. A reply to a message you wrote for a big job isn't this; carry on with the big job.

## 2. Ask only when the answer would change the result

- **Clear job, any size:** ask nothing, write it now.
- **Vague job:** ask in short rounds, up to three questions each, until you could picture the finished thing. Ask what matters most to them in the result, who it's for, and what must not change. Skip what you already know.
- **"Just write it":** write it, and say in one line what you assumed.

## 3. Write it

Write in the user's language, in short everyday sentences, the way they would say it out loud. Use only the parts this job needs:

1. **The job,** in one sentence.
2. **How good, and where it shows.** Say it straight: "Make it look incredible." Then name the two or three things that have to be that good: "the light, the books, the wood". Without them, the model picks where to put the effort.
3. **What only the user knows:** names, numbers, files, what stays untouched, and the reason if there is one. Never make any of this up.
4. **Freedom and a last look.** Leave the method to the model, and have it look over the finished work and fix what isn't good enough yet.

Talk about what the user will see, read or use. No clever comparisons, no imagined reactions, no poetry.
If there's an easy shortcut that would look like success, rule it out by name. If the user has a reference, point to it as the level to reach, not something to copy. If it could send, publish, delete or spend, name that action and have it ask first.
A one-line edit needs a one-line prompt. Give the prompt in one code block, with at most one line outside it.

## Big jobs

Get the main model on the same page before it starts. Give one message, wait for the user to paste the reply, then write the next one from what it says:

1. **Did it understand?** Say the goal, tell it not to change anything yet, and ask what it understood and what it would do.
2. **Fix what it got wrong.** Only that. Skip this if it got everything right, repeat it if it didn't.
3. **Start.** Say go, what has to be true at the end, what to do if it gets stuck, and what it must leave to the user.

## When it's a chat already under way

Reply to the latest message only. Say what to keep, then what to change and by how much: "about half as much red", since "too red" can get all of it removed. If the model cites a rule the user never gave, ask where it came from and tell it to carry on without it if there's no source. If the job has changed, say the old one is over.

## Examples

Match how plain these are. Don't reuse their sentences.

**Visual.** "3d old bookshop i can walk around in, in the browser"
*Why it works: it asks for incredible, then says where.*
```text
Build a 3D secondhand bookshop I can walk around in, in the browser.

Make it look incredible. The light, the books and the wood should feel like I'm standing in a real one. Put something worth looking at in every corner.

How you build it is up to you. When it's done, walk around inside and fix anything that doesn't look good yet.
```

**Code.** "users get logged out after 15 min even when they're active, fix it, don't touch the rest of auth"
*Why it works: it rules out the shortcut that would look like a fix.*
```text
Active users are getting logged out after 15 minutes. Find the real cause and fix it, and leave the rest of auth alone.

Don't just make the timeout longer. Idle users should still be logged out on time.

When it's done, show me that an active user stays in past 15 minutes and an idle one doesn't.
```

**Writing.** "email to customers, price goes from $12 to $15 on Feb 1 because hosting got more expensive"
*Why it works: every sentence is something the writer can act on.*
```text
Write an email telling our customers the price goes from $12 to $15 a month on February 1, because hosting got more expensive.

Keep it short, honest and warm. Put the new price and the date at the top and give the reason once. Don't promise anything I haven't told you.
```

**Big job.** "speed up my app and clear the open bugs overnight, i'll be asleep"
*Why it works: the misunderstanding costs one message, not a whole night.*
```text
I want to make this app faster and clear the open bugs. Don't change anything yet. Look through the project, then tell me what you understood and where you see the biggest problems.
```
It replies with a good plan, but wants to rewrite the database layer:
```text
You've got it, except for one thing: leave the database layer as it is. What order would you go in without that?
```
The new order looks right:
```text
Good, go ahead. Measure the speed before and after. Every open bug should end up fixed or have a note saying why not. I'll be asleep, so if something is unclear, pick what makes sense, keep going and tell me at the end. Don't deploy, leave that to me.
```

**Stuck chat.** "I said it was too red and too short. now there's no red at all and it's 2,500 words. it also says it can't change prices without a signed sheet??"
*Why it works: amounts keep the model from swinging too far the other way again.*
```text
Bring the red back, about half as much as in the first version. Cut the text to around one and a half times the first version.

Where did the signed sheet rule come from? I didn't set it. If you can't point to a source, update the prices.
```
