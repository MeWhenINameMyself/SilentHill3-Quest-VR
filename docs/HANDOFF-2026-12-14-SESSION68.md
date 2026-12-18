# Handoff, 2026-12-14, session 68: SH3 Quest VR 0.1.19 under way

> **Update, 18 December 2026.** The 0.1.19 code in section 4 is now committed on the branch `dev` (it compiles; it has not
> been built, run or tried). Work goes on there, and helpers send pull requests into `dev` (CONTRIBUTING.md). `main` holds
> only releases and these docs. A new report about the handgun, with a picture and its likely cause, is in
> [START-HERE.md](START-HERE.md) and in item 11 of the list. Where this file says "uncommitted" or "working tree", read
> "on `dev`".

Read this whole file before touching anything. Read the list `docs/LIST-0.1.19.md` next. The release before this one is
described in `docs/HANDOFF-2026-12-04-SESSION58.md` (its "Session 67" section and "Next, in order").

## 1. Where things stand

- **Latest release:** v0.1.18, published 2026-12-06.
  - main `6feb515`, tag `v0.1.18`.
  - Release assets: the Quest APK and `SH3QuestVR-0.1.18-PC.zip`.
  - Repo: github.com/moistman42069/SilentHill3-Quest-VR.
- **Last commit:** `fe6c14b` (the session 67 handoff).
- **Working tree (`C:/SH3Quest/SH3QuestVR`):** has UNCOMMITTED 0.1.19 work, listed in section 4.
  - Nothing of it is built or tested yet.
  - The owner's rule is no builds until every list item is coded. Then one build and short checks.
  - The tree has NOT been compiled since these edits. Expect to fix small compile errors at the first build.
  - All the edited files are LF; keep them so.
- **What started this session:** owner message 270 (2026-12-14). It attached a player's PC VR log (kept on the owner's PC, not in the repo:
  3.6 MB, read-only, copy it into its own folder before working on it), and pasted feedback from two players. Its
  instruction, verbatim:
  > "go ahead and refine the next release with these details in mind. go above and beyond and make sure this next
  > release is as perfect as can be. make no mistakes. regress nothing. proceed with list."
- **Record owner message 270** in the next handoff section and the owner-messages log. That log is
  `C:/SH3Quest/notes/owner-messages-sessions1-7.txt`; it ends at 251, and 252-269 are in the SESSION58 handoff's
  sections. Name no player in public notes (they/them).

## 2. Standing rules (from the owner; all still in force)

**Work and builds**
- Never end a turn on your own. Keep working down the list.
- Code every item in batches first. Then ONE build, then the combined short rig checks the changes reach: about 30 minutes
  at most, never a full regress or sweep.
- One `sh3.exe` at a time, and never during a build.
- Use new run IDs every time; runs `vr1991` and up are free. Never overwrite another session's scripts or logs.
- If a kill orphans a rig script, put the inis back:
  - `sh3vr.ini` from `C:/SH3Quest/sh3vr.ini.before-413`;
  - `sh3quest_weapons.ini` from `C:/SH3Quest/sh3quest_weapons.ini.before-639`.

**Editing**
- Edit files with the Edit tool (Read first) or plain sed only. Do not edit them with Python scripts; this session broke
  that rule once, and the result was checked.
- Write scripts with the Write tool, keep them LF, and run them with `C:/SH3Quest/venv/Scripts/python.exe -I script.py`.
- Never use `python -` heredocs in Git Bash.

**Pictures and quality**
- Check every picture whole: the weapon's direction, stretched faces, the hands, how a person really holds that weapon.
- For any visual fault, look first at the PC VR mod's source, `C:/SH3Quest/refs/Silent-Hill-3-VR-Mod`, for a fix already
  made.
- Delete each run's pictures once checked (C: is near full), but keep the release baselines.
- Every VR action has a sound. Option names are as players say them.
- Grips and IK:
  - Never forget the 12-section grip brief, `C:/SH3Quest/notes/owner-199-207-brief.md`.
  - The 0.1.17 grips "we nailed it": regress nothing.
  - Tag `port-base` (`docs/PORTING-BASE.md`) stays the base for the other Silent Hill ports.

**Release**
- Before publishing, re-check every feature (reloads named) on the release build itself. Older sim runs do not count.
- Send the owner the pistol picture before packaging.
- Fix every known fault before publishing. Never offer known items after a release.
- Publish without asking when done.
- Issues 1-3 stay open. Reply to issue 4 only on the owner's word.

**Security**
- Never print the release key's passwords. The key lives in `C:/SH3Quest/keys` and never goes in the repo.
- Never put the owner's email or personal details in public files or outside requests.
- Commit as moistman42069 with the GitHub noreply address. End every commit with
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- No commit unless asked, except the release commit and its handoff commit.

## 3. The players' reports (paraphrased; the owner pasted them)

**Player A (PC VR: SteamVR, a Quest through Steam Link, RTX 4070, 72 Hz, 179 cm)**
- Shotgun hand positions are "kinda bad but functional".
- The pistol magazine's rotation is odd. They want it vertical in the palm, to push it naturally into the magwell.
- They want a toggle to stop the left hand letting go by itself when it gets too far from the weapon while two-handing:
  "never let go ... until i deliberately release the grip".
- "Couldn't seem to grab the flashlight at all."
- A way to grab beef jerky and drop it, e.g. from the left buttock: release the grip and it goes on the ground at your
  feet, as if placed from the inventory.
- The reticle still isn't aligned with the handgun (they did not check the shotgun).
- More weapon position and rotation controls: rotate ONLY the gun in the hand, not the hand, plus yaw (left/right)
  controls for the gun and for the hand.
- A grabbed item could attach to the hand that grabbed it, and releasing the grip "Takes" it.
- The reticle seemed textureless: "maybe it was always on even though it was set to off".
- "My health and such on my wrist was gone even though the options was enabled."

**Player B**
- A Quest 2 standalone was choppy. PC was great (2500+ resolution, 120 fps, Steam Link).
- The mall has a section where the original game's fake motion blur is painful in VR.
- "A few meshes like the gun being broken when empty."
- No way to turn off haptics: the constant vibration from just walking around drains the battery and is distracting.
- "The IK arms don't stretch/follow body so the gun is in the wrong spot all the time when reaching out with arms."

### What the log showed

The log is about 557k frames, two hours.

- **Wrist bar:**
  - It showed in 22 of 1489 first-person checks ("can 1" in its 240-frame log line).
  - The watch faced the eyes (faces > 0.643) in 269 checks, but the eyes were within 35 degrees (look > 0.819) in only 23.
  - With faces > 0.5 and look > 0.643 it would have shown in 113.
- **Flashlight:**
  - It was taken only 3 times, at 4.1, 6.4 and 7.2 cm from the pocket. The player had set "Chest flashlight radius" to 8.
  - Each time the SAME left-hand press also took the steel pipe's second grip. That is a bug: one press did both.
  - The pocket sits 12 cm ahead of the eyes' plane, likely in the air in front of the lamp as drawn.
- **Two-hand release:** frame 557408, "left handgun's second grip: 0.35 m out (over 0.30)".
- **Weapon adjustments:** the player stepped "Weapon in hand" and "Weapon angle" many times (up to ±6 degrees, up to
  2.5 cm right).
- **Guide dot:** turned off at frame 406233 (of 558587).
- **Arms:** the ik_check "VR check" line counts 133,519 of about 749k hand-frames (18%) "past her reach".
- **Aim-to-grip angle:** the measured angle is 60 degrees, the same as on the Quest, so SteamVR is not the cause of the
  grip or aim faults.
- **Vibration:** no vibration lines in the log.
  - The per-step buzz (`footstep()`, under "Extra vibration" = The whole world, the default) is what buzzes all the time
    while walking.
  - The Vibration page already exists in the VR menu (hold the left menu button for a second). The player did not find
    it, so it needs a README line.

## 4. Done this session (uncommitted, not built)

1. **`docs/LIST-0.1.19.md`** (new): the 15-item list. It is the plan; work from it.
2. **`src/vr/sh3vr_internal.h`** (Options): new fields.
   - `two_hand_keep = false`.
   - `arms_long = true`.
   - `jerky_pocket = true`.
   - `haptic_steps = false`.
   - The `haptic_extra` comment no longer lists steps.
3. **`src/vr/sh3vr.cpp`**:
   - **New rows in kRows:**
     - "Keep two-hand grip until you let go" (Hands and weapons), after Two-hand grips.
     - "Arms as long as yours" (View), after "Heather's arms follow your hands".
     - "Beef jerky at your back hip" (Hands and weapons), after "Grab magazines anywhere".
     - "Vibration on footsteps" (Vibration), after "Extra vibration".
   - **Quest 2 (item 9, DONE in code):**
     - `quest_2` is set from `ro.product.device == "hollywood"`.
     - `device_tune(Options&)` sets 72 Hz and foveation 3 (High) on a Quest 2. It is applied in `device_defaults()`
       (before sh3vr.ini is read) and to the `d` defaults of the `defaults < 6` block.
     - `kDefaultsVersion` is 9.
     - A new `defaults < 9` block moves a Quest 2's saved 120 Hz to 72 and its saved foveation 2 to 3, once. Values the
       player chose stay. On other headsets it only re-saves the file (so it says 9) and logs.
   - **Wrist bar (item 1, DONE):**
     - New constants `kWatchFaces = 0.5f` (cos 60) and `kWatchLook = 0.643f` (cos 50), used in `show_wrist_bar`.
     - The log line now says "from 0.50" and "from 0.64", and the comment above the function is updated.
4. **`src/vr/sh3vr_ik.cpp`:** `footstep()` returns unless `opt.haptic_steps` (item 12, code part DONE).
5. **`src/vr/sh3vr_combat.cpp`:**
   - **Item 3, DONE:** in `update_two_hand`, after `on = away < limit;`:
     ```
     if (!on && o.on_foregrip && opt.two_hand_keep) on = true;
     ```
     plus a log line, at most 20 times: "kept ... second grip ... m out".
   - **Item 2, PART:**
     - The release/no-take gate of `update_two_hand` has `|| hand_holds_thing(oh)`.
     - `bool hand_holds_thing(int h)` is defined right after `light_hand`'s declaration (about line 1590). It returns
       `light_hand == h` for now; add the jerky hand when item 6 is coded.
     - So the flashlight in the off hand never also takes a second grip.
     - The rest of item 2 (the pocket's place, the nearer of the two winning) is NOT done: see section 5.
6. **`android/.../Options.java`:**
   - `DEFAULTS_VERSION = 9`.
   - `QUEST_2` (Build.DEVICE "hollywood").
   - `REFRESH_DEFAULT` and the new `FOVEATION_DEFAULT` are blank finals set in a static block after `QUEST_2`: "72"/3 on a
     Quest 2, else "120"/2. They are declared before `ALL`, which uses them.
   - The refresh and foveation help texts mention the Quest 2.
   - New rows: two_hand_keep, arms_long, jerky_pocket and haptic_steps, with help texts.
   - The haptic_extra help no longer says footsteps.
7. **`android/.../Config.java`:** `newDefaults()` has a `version < 9 && QUEST_2` block: a saved 120 becomes
   REFRESH_DEFAULT, and a saved foveation "2" becomes FOVEATION_DEFAULT.
8. **Scratch tools (not in the repo):**
   - `C:/SH3Quest/rigtools/s68/peread.py EXE VA COUNT` prints dwords at a virtual address.
   - `C:/SH3Quest/rigtools/s68/pefind.py EXE VALUE` finds a dword's addresses.
   - The game's original exe is `C:/SH3Quest/gamedir/sh3.exe`; there is also a copy at `C:/SH3Quest/SH3QuestVR/game/sh3.exe`.

**IMPORTANT:** the rows "Arms as long as yours" and "Beef jerky at your back hip" exist but do nothing yet. Either code
items 13 and 6, or take the rows out (game and launcher) before any release.

## 5. What is left, item by item (numbers as in LIST-0.1.19.md)

### Item 2: Flashlight pocket at the lamp as drawn (rest of it)

1. **Record the drawn lamp.** In `combat_flashlight_place` (sh3vr_combat.cpp, about line 7020), right after the
   validity check (first person, map ready, player valid, p0 finite), compute
   `ik_chest_carry(p0, carried)` EVERY frame, whatever the mode. p0 is the game's chest light point, which
   0x475E00 rebuilds each frame from her model, so it is fresh even while the light is held. Store it in a static:
   `chest_lamp_world`, `chest_lamp_frame = rt_frame`.
   - Today `ik_chest_carry` is only called in the `opt.flashlight == 0` branch.
   - `combat_flashlight_place` is called every frame from sh3.c `sub_00457AC0` (sh3.c about line 745).
2. **Use it as the pocket.** In `holster_place(kLightPocket)` (about line 1690), use
   `tracking_point(chest_lamp_world)` when `chest_lamp_frame >= rt_frame - 2` and the point lies within about 0.6 m of
   `level_eyes(fi.head)`. Otherwise keep today's `{0, -0.22H, -0.12}`.
   - `tracking_point` is in sh3vr.cpp (about line 701); hands map 1:1 in metres relative to the head, so this is where
     the drawn lamp is for the player's hand.
   - Log the pocket's offset from the old place once (a "testing:" line).
3. **The nearer of the two wins.** In `update_holsters` (about line 4285), at a grip-down over kLightPocket, when the
   main hand holds a weapon with a second grip (`wf_one_hand.placed && wf_one_hand.hold->second`):
   - compare the distance to `second_spot(wf_one_hand)` (and, with grip_anywhere, the distance to the weapon's line)
     against the distance to the pocket;
   - if the weapon is nearer, do not take the light, so `update_two_hand` (which runs after `update_holsters`,
     about line 5751) takes the grip;
   - if the light is nearer, take it; `hand_holds_thing` then keeps the second grip off.
4. **Log near-misses.** A grip-down by a free hand within 2x the radius of the pocket that took nothing gets a line
   ("the flashlight's pocket missed by %.1f cm"), at most 20.
5. **Checks:**
   - Rig: take the flashlight with the steel pipe and with the handgun in hand. Read the log for one take each and no
     second grip.
   - A picture of the hand at the drawn lamp.
   - Script templates: `tools/sim/*.txt`; earlier flashlight runs in the SESSION58 handoff.

### Item 4: More weapon angle rows

- **The VR menu weapon page:**
  - `sh3vr_menu.cpp` `kAdjustNames[4]`.
  - In sh3vr_combat.cpp (about lines 5866-5937): `weapon_adjust_text`, `weapon_adjust_step`, `weapon_adjust_reset` and
    `adjust_value(p, k)`. Today k < 3 is `hand_cm[k]` and k == 3 is `turn_deg[0]`.
  - Steps are 0.5 cm, up to `kInHandMostCm` (5), and 2 degrees, up to 90.
- **"Weapon angle: left / right"** (the hand and the weapon together): k == 4 → `calib[p].turn_deg[1]`. It already
  exists in Calib and in the ini as TurnLeftDegrees, and is applied in `build_frame` (about line 2210:
  `q = q0 * turn rotations`). Check the sign (left is +).
- **"Weapon angle in hand: down / up" and "... left / right"** (the gun only, the hand kept):
  - Add `float hand_turn_deg[2]` to Calib (about line 1165).
  - ini keys `InHandTurnUpDegrees` and `InHandTurnLeftDegrees`: write them in `write_default_calibration` and read them
    in `load_calibration`, clamped to ±30. Update the ini header text.
  - Today the hand pose comes from the weapon frame: `main_hand_pose` → `anchor_hand_pose(f)` / `native_main_pose`
    build her hand from f's axes, so turning f turns the hand too.
  - Way: in `build_frame`, turn the weapon's frame by the in-hand turn about the grip point her fist holds (the anchor
    centre, `anchor_centre(f, a)` in model units, or `hd.palm` + shift for weapons without an anchor). Keep the
    unturned frame (e.g. `f.hand_turn` as a quat and the pivot). Then in `anchor_hand_pose` and `native_main_pose`,
    apply the inverse of that turn about the pivot to the hand pose, so the hand stays where the controller is.
  - Shots, the muzzle flash, the guide dot (`gun_ray`, about line 6295, uses `wf.aim_turn`) and melee hits all follow
    the frame, so they go along the barrel as drawn.
  - The second hand follows the weapon (`second_hand_pose` / `anchor_second_follow`), which is right.
  - Check `in_hand_shift` (about line 1217): it is applied in the unturned hold axes; keep it so.
- **Check:** rig pictures of the handgun with each row stepped ±10 degrees. Read: the hand unchanged against the
  controller, the gun turned in it, nothing in the hand (the brief's <5 mm and 3 degrees), and the shot line along the
  barrel.

### Item 5: The pistol magazine upright in the palm

- **Code:** `sh3vr_parts.cpp` `in_hand_of()` (about line 514) and `part_turn()` (about line 493).
  - Today the part's top (+Y) is along grip -Z (the rod, out of the thumb side) and its front (+X) is along grip -Y.
  - The handgun magazine's centre is at `{0.003 mx, -0.004, -0.066 + top}`.
  - The SMG magazine and the battery use the same frame.
- **First:** take a rig picture of the held handgun magazine (a mag454-style script; see the SESSION58 handoff) from
  the side and from the front. Compare with a real hand holding a pistol magazine for a reload: magazine upright in the
  fist, its top up and out past the thumb and index finger, the index along its front, the rounds facing forward (toward
  the fingertips' side).
- **Then:** turn `part_turn` (or a per-kind turn) to match.
- **Seating does not depend on the magazine's turn**, only on its tip against the well (`update_part` in
  sh3vr_reload.cpp, about line 316: `lateral < 0.045`). But the drawn guide-in (`seating()`, sh3vr_reload.cpp about
  line 849) and `parts_held_ends` and drops use the part's axes. Check that a seat and a drop still look right.

### Item 6: Beef jerky at the back hip

**Reverse-engineering found this session (read from the recompiled code, `src/recomp/gen`):**
- **Item 0x15 (21) is most likely the beef jerky.** Items 9-0x15 keep counts at `short[0x0712CA8E + 2 i]`, and a
  player has item i when bit i of the dwords at `0x0712CA80` is set (GAME_FACTS).
- **`0x004D5F60`** (recomp_0016.c about line 7363) is a two-step action handler.
  - Sub-step byte `0x712C189`.
  - Step 0 calls `0x004962E0` (a gesture start, to confirm), then sets the sub-step to 1.
  - Step 1 clears her walk (`[esi+0x118]` and `[esi+0x11C]` = 0) and calls `0x0060CC90`, then `0x004752B0(esi)` (her
    animation's frame). Once that frame reaches 9, it calls `0x004A24D0()` and `0x00496A20(0x15)` (one item 0x15 used
    up), then sets the sub-step to 2.
- **`0x004A24D0`** (recomp_0012.c line 24230): takes Heather's model (`[0x712C100]`) and walks to bone 13 (likely her
  right hand). It transforms the point (52, -6, 27), lowers y by `[0x690880]`, and calls `0x004BD360(&pos)`, which puts
  the jerky object in the world there.
  - The other caller of `0x004BD360` is `0x0058D5A8` (recomp_0025.c line 24186), probably a room script.
- **Not yet found:** what starts the 0x4D5F60 action (how the inventory's Use of item 0x15 sets it). `pefind.py` found
  no dword 0x004D5F60 in sh3.exe, and no `call` to it appears in gen. It is likely reached by an index into a table of
  action handlers built another way, or through `0x00495B60`-style action requests (her action request
  `0x712C64A`, played as her action/movement; GAME_FACTS "her gesture" notes).
- **Next RE steps:**
  1. Find the table holding 0x4D5F60 (search gen for `0x4D5F` in data references, `recomp_dispatch.c`, or the action
     tables near the other per-action handlers next to it in recomp_0016.c).
  2. Find what the inventory writes when Use is chosen on item 0x15 (the inventory per-frame code in the 0x5D/0x5E
     ranges).
  3. Confirm the item number with the rig: `SH3_` test switches give items (see GAME_FACTS); log the inventory bit 0x15
     and the item name the inventory shows.

**Design (owner-facing, from the player's words):**
- A pocket at the off hand's back hip (the left buttock when right-handed): `holster_place` offset about
  `{-0.15 mx, -0.42H, +0.12}` (behind; tracking +Z is back). Its own HolsterId (add to `kHolsterCount`, the names, and
  `holster_on`, gated by `opt.jerky_pocket` and owning item 0x15 with a count > 0).
- Grip-down there takes a piece: draw it in the hand (a small brown box part in sh3vr_parts.cpp, or the game's own
  jerky model if it can be found), with a sound (sh3vr_sounds) and a buzz. Add the jerky hand to `hand_holds_thing`.
- Grip-up: the game's own use as the inventory does it, so she bends and places it at her feet, the count goes down,
  and dogs come.
  - Best: start the same action the inventory starts.
  - Fallback: call `0x004BD360(&pos)` with a point at her feet below the hand, and `0x00496A20(0x15)`.
- Use the item only on release, never on take. A take with the item missing does nothing (a light click).
- In third person: the pocket works the same (holsters work in third person).

### Item 7: An item taken by hand drawn in the hand

- **How it works today:** "Take items with your hand" (`update_grabbing`, sh3vr_combat.cpp about line 4730) runs the
  game's own action check at the palm on grip-down; the game then plays her pick-up (bend, item display, message).
- **The player's idea:** the item's model attaches to the hand and is taken when the grip releases.
- **What is known:**
  - A floor item's model is the room's (`0xBA9610` list, GAME_FACTS "floor items").
  - The pick-up dispatch is `0x4B8040` (record `0xBA95D0`).
  - The item display draws its model through `0x00599B70` (GAME_FACTS session 32).
- **Possible plan:** on grip-down over a floor item (`hover_event >= 0x400`), keep the hand closed on it. Draw the
  item's model at the hand (find which draw call draws that floor item's mesh; d3d8.c can re-place a draw, as for the
  weapon). On grip-up, run the pick-up as now.
- If drawing it is not possible in this release, at least move the take to grip-up, with the hand closed on the spot
  until then (the item stays put). Decide after a short look; record the decision in the release notes.

### Item 8: The guide dot

- **The dot:** `show_guide_dot` (sh3vr.cpp about line 2303) draws CrosshairLayer kind 7 (a thin ring, red, opacity 90,
  size dist x 0.012) at `guide_hit` (sh3vr_body.cpp about line 6263), which lies on this frame's barrel line from
  `gun_ray` (sh3vr_combat.cpp about line 6295), so it is on the drawn barrel by construction.
- **"Not aligned":** probably the sight line, which sits above the barrel (the eye looks down the sights, not the bore).
  Take a rig picture from an eye placed behind the handgun's rear sight (and the shotgun's bead). If the sights and the
  dot disagree, consider aiming the dot and the shot along the sight line: the line from the rear sight through the
  front sight, from the model, converging at the probe distance. Check the PC VR mod first
  (`refs/Silent-Hill-3-VR-Mod`) for how its laser or crosshair is placed.
- **"Textureless":** add a new crosshair kind, a soft round glow (bright centre, fading edge), in
  `src/vr/crosshair.h` / `xr_openxr.cpp` (`draw_crosshair` / `render_crosshair`, about lines 2490-2657; it is a quad
  layer with BLEND_TEXTURE_SOURCE_ALPHA). Use it for the guide dot.
- **"Maybe always on even though set to off":** the code gates on `opt.laser`. Check in the rig that turning "Guide dot"
  off in the VR menu hides the layer that frame (that `hs->show_crosshair(c)` with `c.shown == false` really hides the
  quad on PC and Quest), and that no other path draws a dot: the per-weapon `ShowGuideDot` in sh3quest_weapons.ini, and
  `calib[p].guide_dot`.

### Item 10: The mall's "fake motion blur"

- **Not identified.** Known screen effects (sh3.c about lines 640-712; GAME_FACTS):
  - `0x420370` runs the jump table `0x420778`:
    - mode 1 = film grain `0x41C090` (option);
    - mode 2 = double picture `0x41FF80` (left out in VR);
    - modes 3-7 = through `0x41E200` (DoF, left out in VR).
  - `0x41CBA0` (the frame copy) is called only by that pass.
- **Likely candidates:** the frame copy blended over the next frame (an afterimage), or a room's own effect.
- **Plan:**
  - Log `0x420370`'s mode per room (`MEM` of its selector; read `/tmp/f420370.c`-style extracts from gen, or look again
    in recomp for 0x420370) with the room number.
  - Run the rig in the mall. After the nightmare's death the game puts her in the mall women's restroom: GAME_FACTS
    session 17, run vr251's way.
  - Find the section with the effect; check the PC VR mod's source for what it disables there.
  - Add a switch "Motion blur" (View page, off in VR) that skips it, in the game and the launcher.

### Item 11: "The gun broken when empty"

- Rig: empty the handgun (slide locked back after the last round), and the SMG and shotgun. Take pictures in first
  person.
- Suspects:
  - the slide's moving faces (`kSlideVerts`, sh3vr_parts.cpp about line 600) drawn back leaving a hole or stretched
    faces;
  - the game's own empty-gun mesh, or its magazine group (`kGroupMag`) hidden.
- Compare with the game's third-person draw of the empty gun.

### Item 12: Vibration (rest of it)

- The code is done (`haptic_steps`).
- Still to do: README, `docs/README-PC.txt` and `docs/CONTROLS.md` say how to open the VR menu (hold the left menu
  button for a second) and that its Vibration page turns vibration, footsteps and the rest off.

### Item 13: Arms as long as the player's (`opt.arms_long`, row already added)

- **Why:** for a 179 cm player her arms are 8% short relatively, because hands map 1:1 in metres from the head while
  she is 1.65 m. 18% of hand-frames were past her reach, and past reach the hand stays at the arm's end and the weapon is
  pulled back (`main_pull` / `reach_pull`).
- **Constraint:** `kArmStretch = 1.0` (sh3vr_ik.cpp about lines 98-110). Owner 207's brief says no arm stretching
  (1.12 → 1.04 → 1), so do not stretch. Scale her bones instead, which keeps the proportions right.
- **Plan:**
  - `s = clamp(player_height_m() / 1.65, 1.0, 1.2)` when `arms_long`, else 1.
  - Solve the arm with the target pulled toward the shoulder by 1/s, then scale the arm chain about the shoulder:
    - scale each bone's axes along the bone's length: `r'_i = r_i + (s-1) u_i Σ_j u_j r_j`, where u is the bone's unit
      direction (Bone `{Vec3 r[3]; Vec3 o;}` world matrices, which may carry scale);
    - put the elbow and the hand at their scaled places;
    - move the hand and the fingers rigidly (no scale).
  - Multiply the reach and l1/l2 by s in `ik_arm_reach` (about line 3364) and `ik_wrist_for_pose`.
  - Make `ik_check` accept the scaled lengths.
- **Checks:** run with `QUEST_SIM_*` height 1.79 and 1.65. Expect:
  - at 1.65 nothing changes (s = 1);
  - at 1.79 "past her reach" falls well under 18%, no stretched faces at the elbow or shoulder (picture), the grips
    unchanged (hold193 pictures against the 0.1.18 baselines).
- High risk: do it carefully, last of the IK work, and regress nothing.

### Item 14: Shotgun hands

- Take rig pictures of both hands on the shotgun (`tools/sim/sg883`-style).
- Compare with port-base and the brief. Converge on the known-good places past runs found (memory "Converge on known-good
  grips"); never revert to old code; no grip research.
- Improve only what is clearly wrong, and keep the owner-approved grips.

### Item 15: Build, check, publish 0.1.19

1. One PC build:
   ```
   cd /c/SH3Quest/SH3QuestVR && timeout 900 cmd //c "tools\\build_pc.bat" > /c/SH3Quest/build_pc_456.log 2>&1
   ```
   then grep "BUILD OK". The last build was 455.
2. Targeted rig checks, ~30 min total, new runs from vr1991 (checks script template `C:/SH3Quest/checks1985.sh`; scripts
   door452, fight454, mag454, inventory_click, flashlight, pics383, hold193, sg883, plus new ones for items 2, 4, 5, 6,
   8, 10, 11, 13). The PC null-driver test is `tools/pcvr_null.ps1`.
3. Read every picture. Send the owner the pistol picture (SendUserFile) before packaging.
4. Docs:
   - `docs/RELEASE-NOTES-0.1.19.md`;
   - README, `docs/CONTROLS.md`, `docs/README-PC.txt`;
   - the launcher's What's new;
   - a "Session 68" handoff section, with owner message 270 recorded.
5. versionCode 20. Quest APK:
   ```
   source /c/RACQuest/env.sh; C:/SH3Quest/venv/Scripts/python.exe -I tools/build_quest.py --release
   ```
   then `tools/apkcheck.py`. PC zip: `tools/package_pc.py 0.1.19` (remove the old zip first).
6. Re-check every feature on the release build itself (reloads named).
7. Release commit, tag v0.1.19, push. `gh release create` with the APK and the zip; check the digests; copy both to
   `C:/SH3Quest`.
8. Handoff commit. Update the memory (`sh3-quest-idea.md` and its MEMORY.md line). Delete the checked pictures.

## 6. Order for the next session

1. `git status` and `git diff`: confirm section 4's changes are there.
2. Item 2 (rest), then items 4, 5 and 12 (docs part).
3. The RE for items 6, 10 and 7 (short, targeted), then code them.
4. Items 8 and 11 (rig pictures needed first: put them in the one check run after the build, then fix and re-run only
   those).
5. Item 13 (arms), then item 14 (shotgun).
6. Item 15.

Pictures needed before some fixes (5, 8, 11, 14) can share one rig session with the first build. That is allowed: it is
the one build after coding everything that can be coded blind; the fixes then need a second build.
