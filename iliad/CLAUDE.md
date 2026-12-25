# How we work on the Iliad

The rules for every film are in `../CLAUDE.md`: showing before building, the four questions, the fresh viewer, the checks, rendering, working in several sessions. They hold here too. This page has only what is the Iliad's own.

What the film is and how it looks: `GUIDE.md`. The scenes: `OUTLINE.md`, `screenplay/`. The state of every scene, and the commands: the episode's `STATUS.md` (`ep1/STATUS.md`). First agreed 2026-12-22, rewritten 2026-12-24 after looking back over Episode 1.

## An episode

1. **Words.** The script is checked against Homer. A fresh viewer (below) tells what they understood. The narrator reads the whole episode. When the user has approved that reading, the words are locked: a line changes only if it is wrong or unclear. In Episode 1 the words went on changing while scenes were being drawn, and scenes were rendered again each time.
2. **Rough cut** of the whole episode, with plain boards. The user watches it once without stopping, and all the notes are mended in one round.
3. **The sample scene:** the user says yes to its faces and its movement.
4. **The other scenes,** vase scenes first. Before a 3D scene is rendered, there is a rough Mongolian reading of it, so that its shots leave room for both languages.
5. **A fresh viewer again,** on the finished cut, and once a real person who doesn't know the story.
6. **The final,** rendered once, and published. Only then is the next episode built.

## A scene

1. **Read before drawing:** the lines in Homer, and the finds. What came to mind first here was modern or northern: a log cabin, a gabled house, a toy castle.
2. **See what is there.** People, bodies, Troy, halls and ships are in `ep1/people_fine.js`, `cast.js` and `bodies.js`; `ep1/lineup.sh` shows all the people side by side, and each is known from the black shape alone. A thing is drawn once, for every scene.
3. **Show** what is new or most at risk, and wait for the yes.
4. **Build it,** and judge it on the 3D vase, not flat.
5. **The four questions, then the checks** (`../CLAUDE.md`, and below).
6. **Render once,** and show it.

## What the four questions found in Episode 1

The first three come before any stiff arm. That is where most of the user's notes on the story were, and what we overlooked.

1. **A stranger:** the plague looked like fire. Thetis was talked to and not seen. "Because of a woman" could have been anybody.
2. **Homer's:** the script had Thetis at his side, Homer has her in front of him.
3. **Dignity, and here also honour:** a woman the men talk about as a thing has a name and her full size. Whoever is honoured or shamed, we see it happen.

## A fresh viewer

As in `../CLAUDE.md`, twice an episode, not for every scene. It has read Homer, so what it knows from there doesn't count as understood. Leave out what an earlier episode has told.

## Checks

Besides those for every film:

- After a line changes: the scene's length in the script and in `OUTLINE.md`, and every episode where the line returns, word for word (`GUIDE.md`, "Images that return").
- `film.py` printed no WARNING.

## 3D

One moment an episode (`GUIDE.md`, "Two worlds").

- **If a scene needs a face, it belongs on the vase.** Hiding faces in 3D left us with nothing but backs.
- **What matters most comes first:** the shape and the character before light, hair and cloth. The farewell film got the second for days while the people still looked like dolls.
- **Gates,** one round of notes at each: grey shapes with the real voice; one finished still for each camera angle; three seconds of the hardest movement; the whole scene at half size, once. No going back a gate unless something is broken.
- **Two rounds without a clear gain: stop,** and ask whether the vase can do it.
- A new place or light is proved on one still before scenes are planned around it. Next: the firelit hut (Episodes 4, 6 and 9).
- One body serves several people: Chryses for Priam, Andromache for Helen and Briseis, Hector or Achilles for Patroclus. Bake movement and cloth once, then replay.

## Several sessions

Only one session edits the scripts. A change in `ep1/` changes every scene: tell the others.

## This page

It gets no longer than it is now. After each finished scene: which rule helped, which was only in the way? One that hasn't helped in three scenes goes out.
