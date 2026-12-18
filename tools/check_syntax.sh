#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-or-later
# SH3 Quest VR: checks that the VR code (src/vr) compiles. Needs no game files, so anyone can run it; GitHub runs it on
# every pull request (.github/workflows/pr-check.yml). On Windows, in Git Bash, with LLVM's clang++ and the Visual
# Studio C++ build tools installed:
#
#     bash tools/check_syntax.sh <folder holding SDL2/SDL.h>
#
# (SDL2's headers: SDL2-devel-2.32.10-VC.zip from github.com/libsdl-org/SDL/releases, its include folder named SDL2.)
# It does not build the game or try anything: it only finds code that would not compile.
set -u
cd "$(dirname "$0")/.." || exit 1
sdl=${1:-}
[ -f "$sdl/SDL2/SDL.h" ] || { echo "usage: bash tools/check_syntax.sh <folder holding SDL2/SDL.h>"; exit 2; }
cxx=${CXX:-$(command -v clang++ || echo "/c/Program Files/LLVM/bin/clang++.exe")}
bad=0
# (vr_menu.cpp and vr_options.cpp are kept from the earlier ports for reference and are not built: CMakeLists.txt)
for f in src/vr/*.cpp; do
    case $f in */vr_menu.cpp | */vr_options.cpp) continue ;; esac
    if "$cxx" -fsyntax-only -std=gnu++17 -fwrapv -fno-strict-aliasing -DSDL_MAIN_HANDLED -D_CRT_NONSTDC_NO_WARNINGS \
        -D_CRT_SECURE_NO_WARNINGS -D_ALLOW_COMPILER_AND_STL_VERSION_MISMATCH -Ithird_party/khronos/include \
        -Isrc/compat/win -I"$sdl" "$f"; then
        echo "ok    $f"
    else
        echo "FAIL  $f"
        bad=1
    fi
done
exit $bad
