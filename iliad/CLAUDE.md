# How we work on the Iliad

What the film is and how it looks: `GUIDE.md`. The scenes: `OUTLINE.md`, `screenplay/`. The state of every scene, and the commands: the episode's `STATUS.md` (`ep1/STATUS.md`). First agreed 2026-12-22, rewritten 2026-12-24 after looking back over Episode 1.

**The user will ask "is that the best?" Ask it before they do.** In Episode 1 they asked 32 times, and nearly every time we then found weak spots that we could have found first.

## An episode

1. **Words.** The script is checked against Homer. A fresh viewer (below) tells what they understood. The narrator reads the whole episode. When the user has approved that reading, the words are locked: a line changes only if it is wrong or unclear. In Episode 1 the words went on changing while scenes were being drawn, and scenes were rendered again each time.
2. **Rough cut** of the whole episode, with plain boards. The user watches it once without stopping, and all the notes are mended in one round.
3. **One scene first,** finished, as the sample. The user says yes to its faces and its movement before the others are built.
4. **The other scenes,** vase scenes first. Before a 3D scene is rendered, there is a rough Mongolian reading of it, so that its shots leave room for both languages.
5. **A fresh viewer again,** on the finished cut, and once a real person who doesn't know the story.
6. **Full size,** once, when the user asks for it. Published. Only then is the next episode built.

## A scene

1. **Read before drawing.** The lines in Homer, and for every place, building, ship or garment also what has been dug up. Write down what is Homer's and what is ours (`[staging]`). What comes to mind first is modern or northern: a log cabin, a gabled house, a toy castle.
2. **See what is there.** People, bodies, Troy, halls and ships are in `ep1/people_fine.js`, `cast.js` and `bodies.js`; `ep1/lineup.sh` shows all the people side by side, and each is known from the black shape alone. A thing is drawn once, for every scene.
3. **Show one picture, or a few seconds,** of what is new or most at risk. For a matter of taste: two or three ideas side by side, with the one you would take. Wait for the yes.
4. **Build it,** and judge it on the 3D vase, not flat.
5. **The four questions, then the checks** (below).
6. **Render once** at half size (960x540), and show it.

## The four questions

The first three come before any stiff arm. That is where most of the user's notes on the story were, and what we overlooked.

1. **Would a stranger understand it?** Who is this, what do they want, what has just happened? (The plague looked like fire. Thetis was talked to and not seen. "Because of a woman" could have been anybody.) Before cutting a line because the picture says it, make sure that the picture does.
2. **Is it Homer's, and of its time?** Look it up again, also when the script says so: the script had Thetis at his side, Homer has her in front of him.
3. **Does everybody have their dignity, and their honour?** Whoever the men talk about as a thing, the film doesn't: she has a name and her full size. Whoever is honoured or shamed, we see it happen.
4. **What are its three weakest points?** Mend what can be mended now, and tell the user the rest.

## A fresh viewer

Whoever made a scene can't see what is missing in it. So a helper agent that knows nothing of our notes gets only what the audience gets. First the spoken words, in order, without the speakers' names. It says who is speaking, what happens, what each person wants, and where it was lost. Only then the pictures: what do they change? It marks what it knows from elsewhere, because it has read Homer. Leave out what an earlier episode has told, check the rest in Homer, and bring the user a short list with our proposals. Twice an episode, not for every scene.

## Checks

- Frame by frame: no jump that isn't a cut. The last and the first picture of every join, side by side.
- Feet that stand don't slide. Hands, necks and turning heads are looked at in motion, not in a still.
- Sound at -16 LUFS; for the full size its true peak under -1 dB, measured in the finished film, which can be louder than the wav it was made from. Every line has its subtitle.
- After a line changes: the scene's length in the script and in `OUTLINE.md`, and every episode where the line returns, word for word (`GUIDE.md`, "Images that return").
- `film.py` printed no WARNING.
- We can't hear. A speech recogniser tells whether names and words are understood, not whether they sound good: say so.
- A mistake found twice becomes a line here, or a script.

## 3D

One moment an episode (`GUIDE.md`, "Two worlds").

- **If a scene needs a face, it belongs on the vase.** Hiding faces in 3D left us with nothing but backs.
- **What matters most comes first:** the shape and the character before light, hair and cloth. The farewell film got the second for days while the people still looked like dolls.
- **Gates,** one round of notes at each: grey shapes with the real voice; one finished still for each camera angle; three seconds of the hardest movement; the whole scene at half size, once. No going back a gate unless something is broken.
- **Two rounds without a clear gain: stop,** and ask whether the vase can do it.
- A new place or light is proved on one still before scenes are planned around it. Next: the firelit hut (Episodes 4, 6 and 9).
- One body serves several people: Chryses for Priam, Andromache for Helen and Briseis, Hector or Achilles for Patroclus. Bake movement and cloth once, then replay.
- One heavy render at a time, through `scripts/iliad/gpu.sh`, the long ones overnight. No rented machines.

## Sessions, and keeping it safe

- One session edits a file at a time, and only one edits the scripts. Ask before touching what another has changed and not committed. A change in `ep1/` changes every scene: tell the others.
- Commit and push when the user says so, each session its own files. After a finished step, remind them of what isn't pushed.
- `renders/` and the character files are not in git: they belong on an external drive. The disk is small, so frames are deleted once the film is made.

## This page

It gets no longer than it is now. After each finished scene: which rule helped, which was only in the way? One that hasn't helped in three scenes goes out.
