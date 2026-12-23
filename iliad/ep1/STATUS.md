# Episode 1: what exists, what is missing

Rough cut, 2026-12-23: `renders/iliad/ep1/ep1_rough_v15.mp4`, 17:11, half size, with scene numbers and a clock for notes. The script says 14:50. New in it: scene 14 is made, with bodies that walk, Diomedes and the men of Troy. It has every line change of 2026-12-22 and 23 (except the new ending of scene 4); everything else, picture, timing and sound, is that of v14. Of the earlier cuts only `ep1_rough_v10.mp4`, the last flat one, is still beside it.

| # | Scene | World | Starts | Length | Script | State |
|---|---|---|---|---|---|---|
| 1 | The sword | Vase | 0:00 | 0:38 | 0:35 | Made, with sound, verdict awaited |
| 2 | The wrath | Vase | 0:38 | 1:21 | 1:05 | Rough |
| 3 | The father | Vase | 1:59 | 1:11 | 1:05 | Made, with sound |
| 4 | The shore | 3D | 3:11 | 0:52 | 0:40 | Made at half size, with sound |
| 5 | The arrows | Vase | 4:02 | 0:41 | 0:25 | Made, with sound, verdict awaited |
| 6 | The assembly | Vase | 4:43 | 2:48 | 2:45 | Made, with sound, verdict awaited |
| 7 | The hand | Vase | 7:31 | 0:59 | 0:45 | Made, with sound, verdict awaited |
| 8 | The staff | Vase | 8:30 | 1:19 | 1:15 | Made, with sound, verdict awaited |
| 9 | Briseis | Vase | 9:50 | 0:59 | 0:40 | Made, with sound, verdict awaited (moved from 3D to the vase on 2026-12-23) |
| 10 | The mother | 3D | 10:48 | 1:24 | 1:15 | Made at half size, with sound (`renders/iliad/mother/mother_dev.mp4`), verdict awaited. The quick grey version is `mother_grey_v2.mp4` beside it |
| 11 | The daughter | Vase | 12:12 | 0:26 | 0:25 | Rough |
| 12 | The nod | Vase | 12:39 | 1:32 | 1:20 | Made, with sound, verdict awaited |
| 13 | The dream | Vase | 14:11 | 1:34 | 1:25 | Made, with sound, verdict awaited |
| 14 | The ships | Vase | 15:44 | 0:54 | 0:45 | Made, with sound; the user loves it |
| 15 | The one who stayed | Vase | 16:39 | 0:32 | 0:25 | Rough |

Made: 14:51. Still to make: 2:19 on the vase (scenes 2, 11 and 15), nothing in 3D.

- Looks: 23 people, each with their own black shape. `people.js` drew them first; `people_fine.js` draws them again on the same joints, with muscles, folds, real hands and faces, and is loaded after it. `cast.js` is what moves them. Every vase scene, finished or rough, takes its people from there: a change to one of them is a change in all scenes, which then have to be rendered again.
- Still in the plain hand, because only rough scenes show them: Helen, Paris, and the sleeping Achilles of 15. They are redrawn when their scenes are made. Since scene 13 Thersites is in the finer hand (`P.thersites`: he stands or sits on the ground, `.welt` is the mark on his back), and `P.agamemnon({ bust: true })` is the king from the hips up, for a bed.
- The gods since scene 12: Zeus sits (`P.zeus`, his throne can be left out), and his locks hang when he nods (`CAST.mane`); Thetis stands or kneels (`CAST.kneel`); `CAST.sitter(name)` is a god on a stool; `CAST.head(name)` only a head, its zero still at the feet.
- The army is `CAST.soldier(i)`: eight heads, eight shields, no two men beside each other alike, and the same man in the same place in 1, 6, 7 and 8. He sits, stands, walks, and lies dead (`CAST.fallen(i)`, eyes shut).
- An arm in the finer hand is an outline with lines in it, not a line that can be given two ends: move it with `CAST.reach` or `CAST.lay`, never by setting `d`.
- Since v11 every vase scene is on a real clay amphora in 3D (`iliad/vase3d/`, see `GUIDE.md`, "Look"). The scenes are drawn as before; `film.py --film NAME` lights the finished drawing, and the `make.sh` scripts and `--join` take that film (`..._3d.mp4`). The rough boards are on it too, so that the episode has one look; they are still rough. The flat films and `ep1_rough_v10.mp4` are kept to compare.
- Two places where the old man must lie exactly on the man of the 3D shore (end of 3, beginning of 5) have a small correction of the camera, `PINS` in `film.py`. When either scene's camera or the shore changes there, `pin.py` finds it again, and `film.py --clay` makes the two stills for `shore.sh`.
- Scene 1 begins with a real flame near the clay (`SCENES.s1` in `unroll.mjs`), in place of the flat one's circle of light.
- Each place has its own clay since v8 (rule in `GUIDE.md`, "Look"): Troy cream in 2 and at the end of 14, Olympus white in 12, the rest orange, night black in 5. A board says so with `places: [[from u, to u, 'troy']]`; a finished scene calls `CAST.grounds` itself.
- Sound: simple, in `sound.py`; it follows the narration. The duduk is the title phrase of the vase intro, at the title and unfinished at the end. The joined cut (v12 to v15) is at -16 LUFS and its true peak reaches +0.1 dBFS somewhere before scene 12: bring it under -1 for the full-size render.
- The same in every scene: the king's chair behind him and the army sitting in its ring (1, 6, 7, 8), bare masts on the beached ships (as on the 3D shore), and two staffs: the speaker's, with white studs (Achilles swears on it), and the king's (Agamemnon, and Odysseus in 13).
- Scene 4 is finished, but still ends with "Remember him", which is cut from the script. Its lines are typed into `iliad/test/make-scene.mjs`.
- Achilles from behind, seated: `scripts/iliad/achilles.py` makes him (skin, tunic, cloak, hair; `--parts hair --reuse` remakes one piece) and `achilles_move.py` moves his arms, fingers, head, breath and hair. His legs and seat never move. Both 3D scenes use him.
- Scene 10: `scripts/iliad/mother_cut.py` is its shot list and clock (read from the narration), `mother_shot.py` makes the pictures: what he does, the sea going smooth, the mist, the hollow that fills with water. `--grey` is the quick version, `--check` tests his movement in numbers without pictures. The finished pictures are in two layers, all but the mist in Cycles and the mist in Eevee, about 16 s a frame at half size, so some 9 hours for the 84 seconds. `mother_render.sh` makes them all, goes on where it stopped, and ends with `renders/iliad/mother/mother_dev.mp4`.
- One heavy Blender at a time: start every one through `scripts/iliad/gpu.sh COMMAND ...`, which waits its turn. Two at once ran out of graphics memory and both failed.
- Scene 9 is in `iliad/test/briseis/`: `build.mjs --render` (one minute), then `make.sh OUT.mp4 960` (sound from `scripts/iliad/briseis_sound.py`, subtitles, film). It ends on a painted shore in the lines of scene 10's first picture and dissolves into it, so when that picture changes, scene 9 has to be rendered again, and its painted shore checked against it.
- Its 3D version is set aside, not deleted: the yard of Achilles' hall, from what the text and the finds say (`iliad/ACHILLES_HUT.md`), in `scripts/iliad/hall.py`, `yard_still.py` (`renders/iliad/hut/yard.png`), `hut.py` (its toolbox), `men.py` (the two heralds, Patroclus), `briseis*.py`. The place comes back in Episodes 4, 6 and 9.
- Scene 7 was finished in another session, in `iliad/test/hand/` (`renders/iliad/ep1_hand_dev.mp4`). It needs Achilles' `.hd` and `.w-up` groups and his long hair: keep those names. Achilles with his hand on the sword is `CAST.swordsman()`, for scenes 1 and 7.
- Scene 1 is in `iliad/test/sword/`: `build.mjs --render` (one minute), then `zsh make.sh OUT.mp4 960` (sound from `scripts/iliad/sword_sound.py`). It is drawn by scene 7's own code (`hand.js`, stopped at the moment before the hand closes), so a change to scene 7's panel changes scene 1: render both. Beyond the script: the king, the army and the names pale on "no commander" and "no story"; the vase turns back past the pyres and Chryses; it ends on the same spot of bare clay that scene 2 begins on.
- Scene 6 is in `iliad/test/assembly/`: `build.mjs --render --parts 4` (three minutes), then `zsh make.sh OUT.mp4 960` (sound from `scripts/iliad/assembly_sound.py`). Its first picture answers scene 5 (night, fires, and the day comes over the vase), its last is scene 7's first, bird included. The times of words inside a sentence are typed in (`T` in `assembly.js`, and again in the sound script): when its narration is spoken again, they have to be found again.
- Beyond the script in scene 6: what is only spoken of is scratched in the clay (Calchas' bow, the men's prizes, the tripods from Troy, the dog round the king's face, Zeus' eagle), as Athena's gifts are in 7; the king's temper is a flame he swallows, and it climbs into his eyes; the girl stands small on his hand; who loses his prize becomes small, and at "how much greater I am" so do Achilles and the army; the king's shadow takes Briseis.
- Scene 6 opens with the one exception to "the colour never changes under a picture" (`GUIDE.md`, "Look"): the day moves over the standing men and turns black clay to orange. It stays: proposed to the user on 2026-12-23, who went on without objecting.
- The red round the king's eyes (`CAST.wrath`) stays from scene 6 on: it is in 1, 7 and 8 too.
- Scene 8 is in `iliad/test/staff/`: `build.mjs --render`, `film.py --film staff`, then `zsh make.sh OUT.mp4 960` (sound from `scripts/iliad/staff_sound.py`). It begins on scene 7's last picture. Beyond the script: a herald brings Achilles the speaker's staff; the staff is shown as the tree it was, and its leaves are the only green in the episode; the king sits alone and tears his own breast, as Achilles foretells; Briseis is as small as they speak of her.
- Scene 12 is in `iliad/test/nod/`: `build.mjs --render`, `film.py --film nod`, then `zsh make.sh OUT.mp4 960` (sound from `scripts/iliad/nod_sound.py`). Its begging picture comes back in Episodes 3, 4, 8 and 9 (framing in `GUIDE.md`, "Look"). Beyond the script: the throne is empty at first; twelve suns go by; "if I ever did anything for you" shows the hundred arms she once fetched to save him (Il. 1.396); a spindle over Achilles, whose thread breaks; the gods stand with their backs to her; Hera's voice comes from four heads round his ear, and then the real Hera is behind the cloud. His silence is kept at its full length, almost without sound. It ends on a dark beach with two sleeping men, where 13 begins.
- Scene 13 is in `iliad/test/dream/`: `build.mjs --render`, `film.py --film dream`, then `zsh make.sh OUT.mp4 960` (sound from `scripts/iliad/dream_sound.py`). Beyond the script: Zeus' dream is a smoke that takes Nestor's shape, and at "It's a lie" the real Nestor lies on the beach and snores; the four letters ТРОЙ go round the king's head from his waking on, each with its own note, and fall on the ground when Odysseus takes the staff; the king looks between his fingers whether they will go; the men stand like corn, and the wind goes through the ears; Achilles is an outline that grows while the king shrinks on his chair; the welt swells. The ring is silent on "sick at heart", close on four faces, and then they laugh.
- After a change to `unroll.mjs`, compare a few pictures of the 3D film with the flat one, not only the movement: from v11 on Athena's arm in scene 1 was black instead of white, because the tool and the scene used the same class name. And the gold on Olympus' white ground came out as bare clay, because the tool took every colour for the nearest of black, red, white and clay (mended in `vase.c` with scene 12; the scenes on orange clay are the same to the pixel).
- Next: the user's notes on this cut and on scenes 1, 6, 8, 9, 10, 12 and 13; then the last three vase scenes (2, 11, 15).
- Scene 14 is in `iliad/test/ships/` (`renders/iliad/ep1_ships_dev.mp4`): `build.mjs --export`, `film.py --film ships`, then `zsh make.sh OUT.mp4 960` (sound from `scripts/iliad/ships_sound.py`). The walking bodies, the ship, the horses and the chariot are in `bodies.js`. New in the finer hand: Diomedes, and the men of Troy (`BODY.trojan`): soft caps, a Thracian, a horse's tail, and shields with a white toothed rim, where the Achaeans' rim is red.

## Making it again

    node iliad/ep1/voice.mjs                the narration, read from the script; only changed lines are spoken again
    <Blender's python> iliad/ep1/sound.py   the sound under it (or sound.py 6 7 for some)
    node iliad/ep1/build.mjs --export       the boards' folders for the 3D vase (or --export 12 13)
    PY=~/codes/vase3d-test/venv/bin/python
    $PY iliad/vase3d/film.py --film board12 a board on the 3D vase; a finished scene: --film assembly, then its make.sh
    node iliad/ep1/build.mjs --join         the whole episode

When lines are cut or added in the script, the cues in `boards.js` and `sound.py` that count lines and sentences (`c.L(9, 2)`) have to follow.
A finished scene replaces its board in `build.mjs` (see `FILMS` and `ORDER`).
