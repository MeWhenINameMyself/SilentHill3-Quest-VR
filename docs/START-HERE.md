# Silent Hill 3 Quest VR: start here

Handoff for anyone helping, as of 18 December 2026.

## How to use this

**If you are the helper:** give this whole file to ChatGPT, then paste this:

> You are helping me make a pull request for the open-source project described in the attached file. Read all of it
> first. Work on one item at a time. Before you change code, ask me to paste the parts of the files you need, or read
> them in the repo if you can browse it (use the `dev` branch). Give me small edits that show the old lines and the new
> lines, never a whole rewritten file. Do not guess a function or an address: if you have not seen it in the code or the
> docs, say so. Tell me what you could not check. Start by telling me which item you suggest and why.

**Where the work is:** https://github.com/moistman42069/SilentHill3-Quest-VR

- Use the **`dev`** branch. It holds the next release (0.1.19). `main` is the last release (0.1.18).
- Send your changes as **pull requests into `dev`**, one item each. [CONTRIBUTING.md](../CONTRIBUTING.md) has the steps.

## What the project is

Silent Hill 3 (the 2003 PC version) in VR, standalone on a Meta Quest and on PC VR headsets, using the player's own copy of the
game. The game's own code is recompiled to C (from the sh3-nx project), and a VR layer in C++ sits on top. First person with
hands, full arms, real reloading, holsters, two-handed weapons and melee.

| Where | What is in it |
|---|---|
| `src/vr/sh3vr.cpp` | Options, menus, the wrist bar, the guide dot, the frame |
| `src/vr/sh3vr_combat.cpp` | Holding weapons, two hands, holsters, flashlight, melee, calibration |
| `src/vr/sh3vr_body.cpp` | Hands and fingers |
| `src/vr/sh3vr_ik.cpp` | Arms, elbows, wrists, footsteps |
| `src/vr/sh3vr_reload.cpp` | Reloading by hand |
| `src/vr/sh3vr_parts.cpp` | The guns' moving parts, magazines, shells |
| `src/vr/xr_openxr.cpp` | The headset (OpenXR); `xr_sim.cpp` is the scripted test headset |
| `src/game/sh3.c` | Our replacements for parts of the game's own code |
| `android/` | The Quest launcher |
| `docs/GAME_FACTS.md` | What is known about the game's memory and code. Search it before guessing |
| `docs/PORTING-BASE.md` | The approved grips and elbows, and why they are so |

## Where things stand

- **Released:** 0.1.18 on 6 December 2026, as a Quest APK and a PC VR zip.
- **In progress:** 0.1.19, on the `dev` branch. It comes from two players' reports and one player's log.
- **Not tried yet:** the 0.1.19 code so far compiles, but it has not been run or played. Nothing in it is proven.
- The full plan is [LIST-0.1.19.md](LIST-0.1.19.md). The design and code notes for every item are in
  [HANDOFF-2026-12-14-SESSION68.md](HANDOFF-2026-12-14-SESSION68.md). Paths there such as `C:/SH3Quest/...` are on our own PC.

## Newest report: the gun has gaps in it (18 December)

A player on the newest update: "Why is the gun like this? ... this wasn't like this before. 1. It looks like the textures
are bugging out. 2. Not unplayable though, just unpleasant." Their picture shows the handgun held up at a bathroom mirror.
Long thin triangles are missing along the slide, and the wall shows through them in a zigzag.

This is most likely the same fault as item 11 ("the gun being broken when empty").

**The likely cause, from reading the code. Nobody has reproduced it yet:**

- It is missing faces, not a texture fault.
- When the handgun is empty, or loaded but not yet racked, its slide is drawn locked back (`reload_part_back` in
  `sh3vr_reload.cpp`).
- `sh3vr_parts.cpp` draws the slide as its own piece and moves it back. Its list of slide corners (`kSlideVerts`, used in
  `kMovingParts`) only has corners on the gun's bone 0.
- GAME_FACTS says the front of the slide is on **bone 1**: bone 0 ends at x 101.4, and the slide reaches x 137. So the front
  end stays where it is while the rest moves back.
- `mesh_for` gives a face to the slide when two of its three corners are in the list. Along the join, every second triangle
  goes with the slide and its neighbour stays. That would leave exactly this zigzag.

**To find out:** hold the handgun empty in first person and look along the slide. Then load and rack it: the gaps should
close. **To fix it:** the whole slide, its bone 1 front too, has to move as one piece, with no face left across the join.
`part_matches` wants all of a part's corners on one bone today, so that needs to change too. Check the submachine gun's knob
and the shotgun's pump afterwards, as they use the same code.

## What players told us, and where each one is

**Two players after 0.1.18** (one on PC VR through Steam Link, one on Quest 2 and PC)

| They said | State |
|---|---|
| The wrist health and ammo was gone though it was on | Coded, not tried (item 1) |
| Could not grab the flashlight | Half coded (item 2) |
| The left hand lets go of the gun by itself; want it to hold until I release | Coded, not tried (item 3) |
| Want to turn only the gun in the hand, and turn left and right | To do (item 4) |
| The pistol magazine sits at an odd angle in the hand | To do (item 5) |
| Want to grab beef jerky from a pocket and drop it | To do, the option's row is there but does nothing (item 6) |
| A grabbed item should stick to the hand until I let go | To do (item 7) |
| The dot is not lined up with the handgun, looks flat, and may stay on when off | To do (item 8) |
| Quest 2 was choppy | Coded, not tried (item 9) |
| A part of the mall has a fake motion blur that hurts in VR | To do, not found yet (item 10) |
| The gun looks broken when empty | To do, see above (item 11) |
| Cannot turn off the constant buzz from walking | Coded, not tried; the docs still to do (item 12) |
| The arms do not reach as far as mine | To do, the option's row is there but does nothing (item 13) |
| The shotgun's hand positions are "kinda bad but functional" | To do (item 14) |

**Open GitHub issues**

| Issue | State |
|---|---|
| 1. Buttons stop working after grabbing ammo or reloading | Worked on in 0.1.11, 0.1.12 and 0.1.18. A second player wrote that it happens in every fight, two hours before 0.1.18 came out. Nobody has confirmed it is gone |
| 2. Stuck on the ladder in Happy Burger | Ladders were fixed in 0.1.12. A second player reported it the day after, without saying which version. Needs a try on 0.1.18 |
| 3. An option for flat (2D) cutscenes | Added in 0.1.12 as "2D cutscenes". Not confirmed by the player |
| 4. Doors and items stop working in fights, magazines hard to grab, weak melee, the dot is off, wants a PC version | All answered in 0.1.18, but the dot is still reported off (item 8). Not confirmed by the player |

**Also known:** PC VR has had little play on real headsets. Her main wrist bends too far on the shotgun. A player saw objects
vanish in the dark storeroom with the flashlight in the Nightmare Mall, and the cause is not known.

## Good items to take first

These stand alone and do not touch code someone else is in the middle of:

1. **Item 11, the gaps in the gun.** `src/vr/sh3vr_parts.cpp`. Newest report and the best lead.
2. **Item 5, the magazine upright in the hand.** `part_turn` and `in_hand_of` in `src/vr/sh3vr_parts.cpp`.
3. **Item 8, the guide dot.** Draw it as a soft glow, and check that turning it off really hides it. `show_guide_dot` in
   `src/vr/sh3vr.cpp`, `src/vr/crosshair.h`, `draw_crosshair` in `src/vr/xr_openxr.cpp`.
4. **Item 10, the mall's motion blur.** Find it first. `src/game/sh3.c` and the screen effects in GAME_FACTS.
5. **Item 12, the docs.** Say in README, `docs/CONTROLS.md` and `docs/README-PC.txt` how to open the VR menu (hold the left
   menu button for a second) and that its Vibration page turns the buzzing off.
6. **Issue 2, the ladder.** Try it on 0.1.18 and tell us if it still happens.

**Ask before taking** items 2, 4, 6, 7, 13 and 14. They are in the grip and arm code, which is half changed right now and easy
to break.

## Sending your work

1. Fork the repo on GitHub. Clone your fork on the `dev` branch and make a branch for your item, such as
   `item-11-empty-gun`.
2. Open a **draft** pull request into `dev` early, so we know the item is taken.
3. Change only the lines the item needs. One item per pull request. Save files with LF line endings: `git diff --stat`
   should show a few changed lines, not the whole file.
4. Run `bash tools/check_syntax.sh <folder holding SDL2/SDL.h>` if you can. GitHub runs the same check on every pull
   request.
5. Fill in the form: what changed, how you tried it, and what you did not try. Then mark it ready.
6. If GitHub shows a conflict, merge our `dev` into your branch and push again.

Leave version numbers, release notes and `third_party` alone. Never include game files, `src/recomp/gen`, APKs, keys, or a
player's name or log.

## Rules that matter most

- **Break nothing that works.** The grips and elbows as 0.1.17 has them are approved. Read [GRIP-BRIEF.md](GRIP-BRIEF.md) before
  touching a hand or an arm.
- **Judge by the whole picture,** not one number: is the gun pointing right, are faces stretched, would a person hold it so?
- **For a visual fault,** look at how the [PC VR mod](https://github.com/NotGodlikeUwU/Silent-Hill-3-VR-Mod) does it first.
- **Anything a player would notice gets an option,** named in plain words.
- **Say what you did not try.** We run every change on our test rig before it goes in.
- **Never share game files,** and never ask for the signing key.

## What you need

- To read, change and compile-check the VR code: Git, LLVM's clang and the Visual Studio C++ build tools. No game needed.
- To build and run it: also your own PC copy of the game with the unprotected exe named in the README, Python 3, CMake and
  Ninja. For the Quest: Android NDK 27.2, SDK 34 and JDK 17.
- The PC test rig plays a script with a pretend headset and saves pictures, so most things can be checked without a real
  one. The scripts are in `tools/sim`; "For developers" in the README says how to run them.
