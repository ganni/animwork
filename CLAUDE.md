# Rules for every film here

## What is here

- `iliad/`: nine episodes. **Episode 1 is finished and published before anything else.** It has more rules of its own in `iliad/CLAUDE.md`: Homer, the vase, 3D, the steps of an episode.
- `gilgamesh/`, `jangar/`, `dune/`, `geser/`: first versions made elsewhere, each with a README. Of the two Gilgamesh intros, `intro-painted` is the one to go on with.
- `scripts/` and the `.blend` files: the 3D scenes, and the farewell of Hector and Andromache (paused).
- `scripts/listen/`: spot listening, for every film. `node scripts/listen/listen.mjs geser/listen.json`; how to write a film's list stands at the top of `listen.mjs`.

## Making a film

- **The user will ask "is that the best?" Ask it before they do.** In Iliad Episode 1 they asked 32 times, and nearly every time we then found weak spots that we could have found first.
- **Read before drawing:** the source itself, and for every place, building, ship or garment also what has been dug up. What comes to mind first is usually modern. Write down what is the story's and what is ours (`[staging]`).
- **The order:** the words, a rough cut, one finished scene as the sample, the others, a fresh viewer, the final. In full: `iliad/CLAUDE.md`, "An episode".
- **Show before you build:** one picture, or a few seconds, of what is new or most at risk. For a matter of taste: two or three ideas side by side, with the one you would take. Wait for the yes, also after the sample scene.
- **After a change, only the changed places are heard again,** with `scripts/listen/`: at most six, about three minutes, old beside new, one question each. Keep the previous cut until then. The whole film is heard once, at the end.

## The four questions, before anything is shown

1. **Would a stranger understand it?** Who is this, what do they want, what has just happened? Before cutting a line because the picture says it, make sure that the picture does.
2. **Is it the story's, and of its time?** Look it up again, also when the script says so.
3. **Does everybody have their dignity?** Whoever the story treats as a thing, the film doesn't.
4. **What are its three weakest points?** Mend what can be mended now, and tell the user the rest.

## A fresh viewer

Whoever made a film can't see what is missing in it. So a helper agent that knows nothing of our notes gets only what the audience gets. First the spoken words, in order, without the speakers' names: who is speaking, what happens, what does each person want, where was it lost? Only then the pictures: what do they change? It marks what it knows from elsewhere, because it may have read the story. Check its notes in the source, and bring the user a short list with our proposals. Twice a film: on the words, and on the finished cut.

## Checks

- Frame by frame: no jump that isn't a cut. The last and the first picture of every join, side by side.
- Feet that stand don't slide. Hands, necks and turning heads are looked at in motion, not in a still.
- Sound at -16 LUFS; for the final its true peak under -1 dB, measured in the finished film, which can be louder than the wav it was made from. Every spoken line has its subtitle.
- We can't hear. A speech recogniser tells whether names and words are understood, not whether they sound good: say so.
- A mistake found twice becomes a line here, or a script.

## Rendering

- **Only the absolute final is rendered at the best quality.** Everything during development is half size (960x540), to save disk space and computing time.
- A film is final when the user says so. Don't start a full-size render without that, also when a film's own script makes 1920x1080 by default: change the size first.
- One heavy render at a time (16 GB of memory), the long ones overnight. Blender goes through `scripts/iliad/gpu.sh`. No rented machines.

## Sessions, and keeping it safe

- One session edits a file at a time. Ask before touching what another has changed and not committed.
- Commit and push when the user says so, each session its own files. After a finished step, remind them of what isn't pushed.
- A commit's subject starts with its film, and the episode if it is about just one: `iliad ep1: Draw a new herd for scene 6`, `jangar: Draw Sanal carrying his horse`. The 3D farewell is `farewell:`, what serves every film is `all:`. Up to 60 characters. Work on two films is two commits.
- Videos, sound, `renders/` and the `.blend` files are not in git: they belong on an external drive. The disk is small, so frames are deleted once the film is made.

## This page

Every session reads it, so it stays short, and a rule stands here or in the film's own file, never in both. A rule that hasn't helped in three scenes goes out.
