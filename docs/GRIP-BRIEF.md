# The weapon grip and arm brief

The project owner's brief for every grip, hand and arm change (2026-11-28). The 0.1.12 to 0.1.17 releases were made
against it, and the grips and elbows as 0.1.17 has them are approved: keep them. [PORTING-BASE.md](PORTING-BASE.md)
has the values that came out of it. Read this before touching a hand, a grip or an arm.

I want you to comprehensively resolve our recurring weapon grip, wrist alignment, finger placement, elbow positioning and upper-body IK issues. We have attempted to fix these multiple times, but individual adjustments keep introducing inconsistencies or regressions.

Continue from our current working build. **Do not regress any existing functionality.** The objective is to achieve native-quality VR weapon handling comparable to Resident Evil 4 Quest VR and Half-Life: Alyx while retaining Heather's original, fully articulated character model.

## 1. Mandatory reference research

Before implementing anything, download and thoroughly study the relevant source code from these projects:

- https://github.com/rollingrock/Fallout-4-VR-Body
- https://github.com/brunocatani/ROCK
- https://github.com/dabeschte/VRArmIK
- https://github.com/letmein-vr/SHF_UEVR
- https://github.com/jbusfield/SH2_UEVR
- https://github.com/Team-Beef-Studios/Doom3Quest
- https://github.com/KozGit/DOOM-3-BFG-VR
- https://github.com/guillaumeblanc/ozz-animation
- https://github.com/GodotVR/godot-xr-tools
- https://github.com/NotGodlikeUwU/Silent-Hill-3-VR-Mod

Also review our own Halo CE, Jak and Daxter, Ratchet & Clank and Halo MCC VR implementations for any relevant solutions that have already proven successful.

Prioritize FRIK, ROCK, VRArmIK and the Silent Hill f VR mod. Specifically investigate their implementation of:

- Anatomical shoulder and elbow positioning.
- Elbow swivel calculations and dynamic pole vectors.
- Two-bone IK and singularity prevention.
- Wrist rotation and forearm twist distribution.
- Weapon-relative primary and secondary grip transforms.
- Weapon-specific articulated finger poses.
- Two-handed weapon stabilization.
- Animation override ordering.
- Grip transitions and tracking loss recovery.

Actually inspect the implementations rather than simply reading their README files. Identify the relevant files, functions and mathematical approaches. Adapt proven algorithms to our native C++/Android/OpenXR architecture while respecting their licenses.

Do not import unnecessary Unity, Unreal or Windows-specific dependencies.

## 2. Audit our existing implementation

Determine the underlying reasons why our weapon grips keep breaking.

Investigate:

- Incorrect coordinate-space conversions.
- Incorrect bone-local versus world-space transforms.
- Incorrect bind-pose or inverse-bind matrices.
- Controller grip pose versus aim pose confusion.
- Double-applied position, rotation or scale offsets.
- Incorrect weapon mesh origins.
- Incorrect wrist-to-palm transformations.
- Animation updates overwriting our IK.
- Circular dependencies between weapon positioning and hand positioning.
- Different transformations being applied to visible meshes, shadows and mirrors.
- Invalid quaternion calculations or rotation discontinuities.

Do not assume this is simply a matter of adjusting weapon offsets again. Establish the actual root causes before proceeding.

## 3. Unified weapon-relative grip architecture

Establish a single authoritative weapon-gripping system.

Every weapon should have its own validated grip profile containing:

- Primary palm grip position and orientation.
- Secondary palm grip position and orientation, where applicable.
- Wrist alignment.
- Individual finger joint poses.
- Trigger finger placement.
- Thumb placement.
- Valid secondary gripping regions.
- Moving-part grip anchors, where applicable.
- Handedness information.
- Weapon-specific anatomical constraints.

Grip anchors must exist in the weapon's local coordinate space so they remain consistent regardless of Heather's position, orientation, animation, movement or the player's physical height.

Use Heather's actual skeleton and weapon geometry to determine these positions.

Where possible, extract useful grip information from the original game's weapon-holding animations and use it as the foundation for VR-specific refinements.

Do not rely on one universal grip offset for every weapon.

The primary controller should drive the authoritative weapon transform. The weapon's grip anchors should then determine the character's palm and wrist targets, and the arm IK should solve toward those targets.

The visual hand must not independently reposition the weapon after IK has been applied.

## 4. Anatomically correct full-arm IK

Implement or refine our arm solver using proven mathematical approaches from FRIK, VRArmIK and Ozz Animation.

Requirements:

- Dynamic elbow positioning based on shoulder orientation, wrist orientation, torso direction and controller position.
- Anatomically plausible elbow bend directions.
- Stable dynamic pole vectors instead of fixed world-space elbow targets.
- Natural shoulder and clavicle movement.
- Correct upper-arm and forearm lengths.
- Anatomical joint limits.
- Natural forearm twist distribution using available skeleton bones.
- Prevention of excessive wrist bending.
- Prevention of elbow inversion, snapping and spinning.
- Stable behavior near full arm extension.
- Smooth recovery when targets become unreachable.
- No arbitrary arm stretching or dislocated shoulders.

Elbows should naturally respond to different poses, including aiming forward, aiming sideways, holding weapons near the chest, reaching overhead, reaching downward and crossing the arms.

Do not simply force elbows outward or downward at all times. Their positioning should be dynamic and anatomically appropriate.

If reliable elbow tracking is available through supported Quest body-tracking capabilities, use it as an optional weighted input. Otherwise, use a robust procedural solution with temporal continuity.

The system must work properly without body tracking.

## 5. Dynamic finger gripping

Every weapon must be held naturally using Heather's actual articulated fingers.

Implement a hybrid system combining weapon-specific authored poses, controller input and geometry-aware finger constraints.

Requirements:

- Fingers wrap naturally around the actual handle.
- Fingers stop at the weapon's surface.
- No fingers passing through handles or weapon geometry.
- No floating fingers.
- Proper thumb opposition and placement.
- Individual finger-joint articulation.
- Trigger finger placement and movement synchronized with trigger input.
- Natural interpolation between open, partially closed and fully gripping poses.
- Correct finger behavior when gripping weapons with different handle thicknesses.

Use efficient precomputed collision proxies or grip surfaces where necessary for Quest performance.

Do not use generic fist poses for weapons with substantially different geometry.

The hand should look as though it is genuinely holding the weapon, not simply positioned close to it.

## 6. Proper two-handed weapon handling

Implement a stable two-handed constraint system for firearms and melee weapons.

The primary hand should control the weapon's main position. The secondary hand should influence its orientation according to the specific weapon's handling profile.

Requirements:

- Both hands remain correctly attached to their respective grip anchors.
- No feedback loops between the weapon and either arm.
- No sudden weapon rotation when engaging the secondary grip.
- No unstable orientation when controllers move close together.
- Natural positioning of both elbows and shoulders.
- Appropriate grip spacing for long melee weapons.
- Sliding secondary grips where mechanically appropriate.
- Correct handling of moving weapon components, including the shotgun pump.
- Smooth transitions between one-handed and two-handed operation.
- Immediate, clean recovery when the secondary grip is released.
- Proper handling when the player crosses their arms.

For two-handed grips, solve a single authoritative weapon pose from the controller inputs and grip constraints before solving either arm.

Do not allow two separate arm solvers to fight over the weapon's position.

## 7. Validate every weapon individually

Enumerate every usable weapon in Silent Hill 3 directly from the game's weapon registry, including unlockable and special weapons.

At minimum, validate the following categories:

- Handgun.
- Shotgun.
- Submachine gun.
- Knife.
- Steel pipe.
- Katana.
- Maul.
- Stun gun.
- Beam saber.
- Flamethrower.
- Other unlockable and special weapons.

Pay particular attention to weapons with unusual mesh origins, grip shapes, moving components or original holding animations.

Create a shared grip architecture with individual weapon profiles rather than separate, duplicated implementations.

Do not mark the task complete after fixing only the handgun or shotgun.

## 8. Correct animation and IK execution order

Audit and establish a deterministic update pipeline resembling:

1. Sample OpenXR controller and HMD poses.
2. Evaluate the original game animation.
3. Calculate Heather's body, torso and shoulder transforms.
4. Resolve controller-to-weapon grip constraints.
5. Calculate the authoritative weapon transform.
6. Resolve primary and secondary palm and wrist targets.
7. Solve both arm IK chains.
8. Apply wrist orientation and forearm twist.
9. Solve articulated finger poses.
10. Update animated weapon components.
11. Update final skeleton and skinning matrices.
12. Render the same resolved pose consistently in both eyes, mirrors and shadows.

Integrate gameplay, collision, recoil, aiming and physical melee at the appropriate stages so their transforms remain synchronized.

Prevent original game animations from subsequently overwriting the resolved VR pose during normal first-person gameplay.

Preserve original animations during cutscenes, scripted sequences and other situations where they are intentionally required.

## 9. Weapon grip debugging and calibration

Add an optional developer visualization mode showing:

- Actual controller tracking poses.
- Weapon origin and orientation axes.
- Primary and secondary grip anchors.
- Palm and wrist targets.
- Shoulder, elbow and wrist joints.
- Elbow pole vectors.
- Individual finger joints.
- Weapon collision proxies.
- IK target error and reachability.
- Final weapon and skeletal transforms.

Add optional developer controls for adjusting and saving weapon grip profiles in real time.

Correct default profiles must ship with the game. Players should not be expected to manually calibrate every weapon to make basic weapon handling functional.

Implement pose capture and replay where feasible so problematic controller movements can be reproduced deterministically without repeatedly testing manually inside the headset.

## 10. Testing and regression prevention

Build a comprehensive regression test matrix covering every weapon and the following situations:

- One-handed and two-handed gripping.
- Aiming forward, upward, downward and sideways.
- Full arm extension.
- Weapons held close to the face or chest.
- Arms crossing.
- Rapid melee swings.
- Walking, running and physical crouching.
- Recoil and reloading.
- Repeated secondary grip engagement and release.
- Weapon switching and holstering.
- Tracking loss and recovery.
- Recentering.
- Different player heights and arm-length settings.
- Mirror and shadow rendering.
- Cutscene entry and exit.
- First-person and third-person transitions.

Add automated transform and IK validation tests where possible.

Check for bone-length violations, invalid matrices, NaN values, quaternion discontinuities, excessive joint rotation, grip drift, frame-to-frame instability and animation overrides.

As initial measurable targets, aim for less than 5 mm of visual palm-to-grip error and less than 3 degrees of orientation error during settled, reachable gripping poses. Explicitly identify unreachable poses rather than hiding errors by stretching the arms.

Maintain Quest 2 and Quest 3 compatibility wherever already supported, and preserve our existing performance targets. Avoid expensive per-frame allocations, excessive mesh collision queries and redundant IK updates.

## 11. Non-regression requirements

Do not break or remove our existing:

- Full-body IK.
- Finger tracking and articulation.
- Physical melee.
- Physical reloading.
- Holsters.
- Weapon aiming.
- Body shadows and mirror reflections.
- Haptics.
- Physical interactions.
- Cutscene handling.
- Existing VR settings.
- Performance optimizations.
- Original game progression.

Preserve all currently functional features and settings.

## 12. Final deliverables

I expect an implemented and tested solution, not merely a report or another collection of speculative offset changes.

Provide:

- An explanation of the original root causes.
- The specific external implementations and algorithms referenced.
- A breakdown of the new grip and IK architecture.
- The completed weapon grip profiles.
- Regression test results for every weapon.
- Before-and-after comparisons where possible.
- Any remaining limitations, clearly identified.
- A successfully compiled, installable Quest APK for testing.

Do not claim that a weapon has been visually verified in VR unless it has actually been tested. Distinguish automated verification from headset testing.

Work through this systematically. Preserve the current working build as a fallback, fix the underlying architecture, and validate each subsystem before moving on.

The objective is a permanent, reusable, native-quality VR weapon handling framework that we can also adapt to future Silent Hill 2 and Silent Hill 4 standalone VR ports without repeating these same problems.

