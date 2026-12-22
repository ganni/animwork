# Episode 1: what exists, what is missing

Rough cut, 2026-12-23: `renders/iliad/ep1/ep1_rough_v4.mp4`, 16:46, half size, with scene numbers and a clock for notes. The script says 14:30. The user's first notes are in it: the plague is named in scenes 5 and 6, and the Myrmidons in scenes 6 and 15. (`ep1_rough_v3.mp4`: v2 with the finished scene 7. The first version, `ep1_rough.mp4`, 17:17, has only the voice outside scenes 3 to 5.)

| # | Scene | World | Starts | Length | Script | State |
|---|---|---|---|---|---|---|
| 1 | The sword | Vase | 0:00 | 0:42 | 0:35 | Rough |
| 2 | The wrath | Vase | 0:42 | 1:17 | 1:05 | Rough |
| 3 | The father | Vase | 1:59 | 1:11 | 1:05 | Made, with sound |
| 4 | The shore | 3D | 3:10 | 0:52 | 0:40 | Made at half size, with sound |
| 5 | The arrows | Vase | 4:02 | 0:41 | 0:25 | Made, with sound, not yet seen by the user |
| 6 | The assembly | Vase | 4:43 | 2:48 | 2:45 | Rough |
| 7 | The hand | Vase | 7:30 | 0:55 | 0:45 | Made, with sound, not yet seen by the user |
| 8 | The staff | Vase | 8:25 | 1:16 | 1:15 | Rough |
| 9 | Briseis | 3D | 9:41 | 0:54 | 0:40 | Grey stand-in. Needs Achilles, Patroclus and Briseis from behind, two heralds, his hut |
| 10 | The mother | 3D | 10:35 | 1:29 | 1:15 | Grey stand-in. Needs Achilles from behind, the shore in grey light, mist |
| 11 | The daughter | Vase | 12:04 | 0:26 | 0:25 | Rough |
| 12 | The nod | Vase | 12:30 | 1:20 | 1:10 | Rough |
| 13 | The dream | Vase | 13:51 | 1:28 | 1:15 | Rough |
| 14 | The ships | Vase | 15:19 | 0:54 | 0:45 | Rough |
| 15 | The one who stayed | Vase | 16:14 | 0:32 | 0:25 | Rough |

Made: 3:39. Still to make: 10:46 on the vase, 2:23 in 3D.

- Looks: one for each main character, in `cast.js`; the finished scenes should keep them.
- Sound: simple, in `sound.py`; it follows the narration. The duduk is the title phrase of the vase intro, at the title and unfinished at the end.
- The boards change only for the user's notes; otherwise only finished scenes go in. The cut has the script as it was before the line changes of 2026-12-22 in scenes 1, 4, 9, 10, 12 and 13.
- Found on 2026-12-23, for the user to decide. Not explained in words: Athena in scene 7, who the Achaeans are, Priam and Hector, Hera, the dream in Nestor's shape (13). "On the twelfth day" (12) sounds like two days after "the tenth" (6). Pictures: Odysseus carries the speaker's staff instead of the king's (13), the king's chair and the sitting soldiers are missing in 7, beached ships have their sails up on the vase but not in 3D.
- Those changes are only in the script so far. In each scene they touch, the voice, the cues in `boards.js` and `sound.py`, and the subtitles follow when the scene is finished. Scene 4 is already finished, so it needs a new ending without "Remember him"; its lines are typed into `iliad/test/make-scene.mjs`.
- The still of Achilles from behind (scene 10, for the user to judge): `renders/iliad/achilles/still_near.png` and `still_wide.png`. Made by `scripts/iliad/achilles.py` (him, already seated: skin, tunic, cloak, hair; `--parts hair --reuse` remakes one piece) and `achilles_still.py` (the picture), under the grey sky of `grey.py`. He has no skeleton yet: nothing on him can move.
- Scene 7 was finished in another session, in `iliad/test/hand/` (`renders/iliad/ep1_hand_dev.mp4`); scene 1 comes from there too. It takes the looks from `cast.js` and needs Achilles' `.hd` and `.w-up` groups and his long hair: keep those names.
- Next: the user's notes on this cut and on the still, then scenes 6 and 8, the 3D scenes 10 and 9, and the other vase scenes.

## Making it again

    node iliad/ep1/voice.mjs                the narration, read from the script; only changed lines are spoken again
    <Blender's python> iliad/ep1/sound.py   the sound under it (or sound.py 6 7 for some)
    node iliad/ep1/build.mjs --render       the boards (or --render 6 7)
    node iliad/ep1/build.mjs --join         the whole episode

When lines are cut or added in the script, the cues in `boards.js` and `sound.py` that count lines and sentences (`c.L(9, 2)`) have to follow.
A finished scene replaces its board in `build.mjs` (see `FILMS` and `ORDER`).
