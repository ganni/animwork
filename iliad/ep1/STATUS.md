# Episode 1: what exists, what is missing

Rough cut, 2026-12-23: `renders/iliad/ep1/ep1_rough_v5.mp4`, 17:07, half size, with scene numbers and a clock for notes. The script says 14:50. It has every line change of 2026-12-22 and 23 (except the new ending of scene 4) and the finished scene 7. Earlier cuts are beside it.

| # | Scene | World | Starts | Length | Script | State |
|---|---|---|---|---|---|---|
| 1 | The sword | Vase | 0:00 | 0:38 | 0:35 | Rough |
| 2 | The wrath | Vase | 0:38 | 1:21 | 1:05 | Rough |
| 3 | The father | Vase | 1:59 | 1:11 | 1:05 | Made, with sound |
| 4 | The shore | 3D | 3:11 | 0:52 | 0:40 | Made at half size, with sound |
| 5 | The arrows | Vase | 4:02 | 0:41 | 0:25 | Made, with sound, verdict awaited |
| 6 | The assembly | Vase | 4:43 | 2:48 | 2:45 | Rough |
| 7 | The hand | Vase | 7:31 | 0:59 | 0:45 | Made, with sound, verdict awaited |
| 8 | The staff | Vase | 8:30 | 1:19 | 1:15 | Rough |
| 9 | Briseis | 3D | 9:50 | 0:55 | 0:40 | Grey stand-in. Needs Achilles, Patroclus and Briseis from behind, two heralds, his hut |
| 10 | The mother | 3D | 10:44 | 1:24 | 1:15 | Grey stand-in. Needs Achilles from behind, the shore in grey light, mist |
| 11 | The daughter | Vase | 12:08 | 0:26 | 0:25 | Rough |
| 12 | The nod | Vase | 12:34 | 1:32 | 1:20 | Rough |
| 13 | The dream | Vase | 14:06 | 1:34 | 1:25 | Rough |
| 14 | The ships | Vase | 15:40 | 0:54 | 0:45 | Rough |
| 15 | The one who stayed | Vase | 16:35 | 0:32 | 0:25 | Rough |

Made: 3:43. Still to make: 11:05 on the vase, 2:19 in 3D.

- Looks: one for each main character, in `cast.js`; the finished scenes should keep them.
- Sound: simple, in `sound.py`; it follows the narration. The duduk is the title phrase of the vase intro, at the title and unfinished at the end.
- The same in every scene: the king's chair behind him and the army sitting in its ring (1, 6, 7, 8), bare masts on the beached ships (as on the 3D shore), and two staffs: the speaker's, with white studs (Achilles swears on it), and the king's (Agamemnon, and Odysseus in 13).
- Scene 4 is finished, but still ends with "Remember him", which is cut from the script. Its lines are typed into `iliad/test/make-scene.mjs`.
- The still of Achilles from behind (scene 10, for the user to judge): `renders/iliad/achilles/still_near.png` and `still_wide.png`. Made by `scripts/iliad/achilles.py` (him, already seated: skin, tunic, cloak, hair; `--parts hair --reuse` remakes one piece) and `achilles_still.py` (the picture), under the grey sky of `grey.py`. He has no skeleton yet: nothing on him can move.
- Scene 7 was finished in another session, in `iliad/test/hand/` (`renders/iliad/ep1_hand_dev.mp4`); scene 1 comes from there too, on the same panel. It takes the looks from `cast.js` and needs Achilles' `.hd` and `.w-up` groups and his long hair: keep those names.
- Next: the user's notes on this cut and on the still, then scenes 1, 6 and 8, the 3D scenes 10 and 9, and the other vase scenes.

## Making it again

    node iliad/ep1/voice.mjs                the narration, read from the script; only changed lines are spoken again
    <Blender's python> iliad/ep1/sound.py   the sound under it (or sound.py 6 7 for some)
    node iliad/ep1/build.mjs --render       the boards (or --render 6 7); run it again if it stops, finished parts are kept
    node iliad/ep1/build.mjs --join         the whole episode

When lines are cut or added in the script, the cues in `boards.js` and `sound.py` that count lines and sentences (`c.L(9, 2)`) have to follow.
A finished scene replaces its board in `build.mjs` (see `FILMS` and `ORDER`).
