# SH3 Quest VR 0.1.19: the list (owner message 270, 2026-12-14)

From two players' reports after 0.1.18 and one player's PC VR log (`sh3 (9).log`: SteamVR, a Quest through Steam Link,
72 Hz, 179 cm, about 557k frames, two hours). The owner: "refine the next release with these details in mind ... make
no mistakes. regress nothing."

What the log showed is in brackets.

1. **The wrist's health and ammo "gone though the option was on".** [The bar showed in 22 of 1489 checks. The watch
   faced the eyes in 269 of them, but the eyes were within 35 degrees of it in only 23.] Show it when the watch faces
   within 60 degrees and the eyes look within 50 degrees of it (about 5 times as often for this player's way of
   holding the arm). Keep everything else about the bar as it is.
2. **"Couldn't seem to grab the flashlight at all."** [Taken 3 times in 2 hours (4.1, 6.4 and 7.2 cm from the pocket;
   the player's radius was 8 cm). Each time the same left-hand press also took the steel pipe's second grip.]
   - Put the pocket at the lamp as drawn on her chest (the game's light, carried with her pose), with the old place
     kept as a fallback.
   - Where the light pocket and a weapon's second grip are both in reach, the nearer wins, never both.
   - A light buzz when the hand comes over the lamp (as now), and a log line for a press near it that took nothing.
3. **"A toggle to disable the auto left-hand release ... never let go until I deliberately release the grip."** [The
   handgun's second grip let go 0.35 m out, over its 0.30 limit.] A new option, "Keep two-hand grip until you let go"
   (Hands and weapons page, off to start). With it on, the other hand stays on the second grip while its grip is
   held, however far the hands come apart. Everything else that ends the hold still ends it.
4. **"Rotate only the gun in the hand, not the hand, and yaw controls for the gun and the hand."** [The player stepped
   "Weapon in hand" and "Weapon angle" many times.] New rows on the VR menu's weapon page:
   - "Weapon angle: left / right": turns the weapon and the hand together, as "Weapon angle" does up and down.
   - "Weapon angle in hand: down / up" and "Weapon angle in hand: left / right": turn the weapon in her hand about
     her grip, the hand staying on the controller. Shots, the guide dot and the muzzle flash go along the barrel as
     drawn. Each is saved per weapon in sh3quest_weapons.ini.
5. **"The pistol magazine's rotation is odd: vertical in the palm, to push it into the magwell."** The handgun's (and
   the submachine gun's) magazine held upright in the fist: its top up past the thumb and index, its front toward the
   fingers' tips, so a fist held as a hand holds a magazine lines up with the well.
6. **"A way to grab jerky and drop it, e.g. from the left buttcheek."** A pocket at the off hand's back hip. With beef
   jerky in the inventory, the hand closing there takes one (drawn in the hand). Let go, and the game uses it as the
   inventory's Use does: it lies on the ground at her feet.
7. **"A grabbed item could attach to the hand that grabbed it, and releasing the grip takes it."** Look into what
   "Take items with your hand" can do: the item's own model drawn in the hand while the grip is held, taken when it
   opens (the game's pick-up then runs as now).
8. **"The reticle still isn't aligned with the handgun"; "it seemed textureless ... maybe it was always on even though
   it was set to off".** [The guide dot was turned off at frame 406233 of 558587.] A rig picture from behind the
   handgun's and the shotgun's sights; make the dot sit where the sights point. Draw the dot as a soft laser spot
   (a texture, not a thin flat ring). Check that the option off hides it at once and for good.
9. **"Quest 2 standalone was choppy."** On a Quest 2 the game starts at 72 Hz and foveation High (one update of the
   defaults for players who have the old ones). A Quest 3 or Pro keeps 120 Hz.
10. **"The mall has a section that had fake motion blur ... painful in VR."** Find the effect (a rig run in the mall),
    then leave it out in VR by default (an option keeps it).
11. **"A few meshes like the gun being broken when empty."** A rig picture of the empty handgun (slide locked back) and
    the other guns empty; fix what is drawn wrong.
    A second player on the newest update sent a picture (18 December): the handgun with long thin gaps along its slide, the
    wall showing through in a zigzag. Likely the same fault. From reading the code, not reproduced yet: the slide's front
    is on the gun's bone 1 and `kSlideVerts` has only bone 0, so with the slide locked back the front stays, and the faces
    across the join are split two ways (`mesh_for`, two corners of three). See START-HERE.md.
12. **"No way to turn off haptics; the constant vibration from just walking around."** A new switch, "Vibration on
    footsteps", off to start. The vibration options get a line in the README and the PC README (the VR menu's
    Vibration page: hold the left menu button).
13. **"The IK arms don't stretch / follow body, so the gun is in the wrong spot when reaching out."** [18% of hand
    frames were past her reach for this 179 cm player.] Her arms as long as the player's: her upper arm and forearm
    scaled by the player's height against hers (1.0 to 1.2), so a tall player's reach is hers. A new option, "Arms as
    long as yours", on to start.
14. **"Shotgun hand positions are kinda bad but functional."** Rig pictures of both shotgun hands; make them better
    without moving anything the owner approved (port-base).
15. Then one build, the checks the changes reach, every picture read, the pistol picture sent to the owner, the docs,
    and 0.1.19 published (Quest APK and PC zip).
