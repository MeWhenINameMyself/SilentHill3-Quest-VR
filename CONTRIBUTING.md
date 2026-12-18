# Helping with Silent Hill 3 Quest VR

Start with [docs/START-HERE.md](docs/START-HERE.md): where things stand, what players reported, what is left to do.

## The two branches

- `main` is what is released. Nothing is merged into it until a release.
- `dev` is the next release being made. **Every pull request goes into `dev`.**

## Making a pull request

1. Fork the repo on GitHub, then get your copy on the `dev` branch:
   ```
   git clone -b dev https://github.com/YOUR-NAME/SilentHill3-Quest-VR.git
   cd SilentHill3-Quest-VR
   git remote add upstream https://github.com/moistman42069/SilentHill3-Quest-VR.git
   git checkout -b item-11-empty-gun
   ```
2. Tell us which item you are taking by opening the pull request early as a **draft**. That way two people never do the
   same one.
3. Make the change. Keep to that one item.
4. Push, and open the pull request into **`dev`** on `moistman42069/SilentHill3-Quest-VR`. Fill in the form it shows.
5. GitHub checks that the VR code still compiles and that nothing forbidden slipped in. A red cross means it needs a fix
   before it can be merged (open "Details" to see why).
6. If `dev` moved on while you worked:
   ```
   git fetch upstream
   git merge upstream/dev
   ```

## What makes a pull request easy to merge

- **One item or bug each.** Three small ones are far better than one big one.
- **Change only the lines you need.** No reformatting, no renaming, no moving code around. The big files
  (`sh3vr_combat.cpp`, `sh3vr_body.cpp`, `sh3vr_ik.cpp`) are worked on by others at the same time.
- **Save files with LF line endings.** `git diff --stat` should show only the few lines you changed. If it shows the whole
  file, your editor changed the line endings. With ChatGPT, ask for small edits to put in by hand, never a whole new file.
- **Say honestly what you tried.** "Only read, not run" is fine: we try every change on our test rig before it goes in.
- **A new behaviour gets an on/off option** named the way a player would say it, such as "Max draw distance". An option
  needs its field in `Options` (`src/vr/sh3vr_internal.h`), its row in `kRows` (`src/vr/sh3vr.cpp`) and its row in the
  launcher (`android/app/src/main/java/dev/sh3quest/vr/Options.java`).
- **Leave alone:** version numbers, release notes, the launcher's What's new, and anything under `third_party`.
- **Credit** anything you bring in from another project in [CREDITS.md](CREDITS.md) and [NOTICE](NOTICE), and check its
  license first.

## Never in a pull request

- Any file from the game, `sh3.exe` included, or the code made from it (`src/recomp/gen`).
- APKs, builds, signing keys or passwords.
- A player's name or their log file. Say "a player".

## Building and trying it

- **Without the game** you can still read the code, change it, and check that the VR part compiles:
  `bash tools/check_syntax.sh <folder holding SDL2/SDL.h>` (the script says where to get SDL2's headers).
- **With your own PC copy of the game** you can build and run it: see "For developers" in [README.md](README.md). The code is
  recompiled from the unprotected exe whose SHA-1 is given there. We cannot send you any game file.
- The official APK is signed with the project's own key, so an APK you build yourself will not install over the released one.

## For the project owner: merging

1. Open the pull request. Wait for the green tick (the first time someone new sends one, press **Approve and run**).
2. Have it built and tried on the rig first. With Claude, say: *"Check pull request N: build it, run the checks it reaches,
   show me the pictures, and merge it into dev if it is good."*
3. Press **Squash and merge**. If GitHub says there are conflicts, ask the helper to merge `dev` into their branch.
4. When the release is ready, `dev` is merged into `main` and tagged.
