# Ultima III: Exodus NES Visual Fixes

**Smoother map scrolling and less flicker for the original NES game.** v1.0 by RetchERezzed.

Only the picture is fixed. Maps, artwork, text, music, rules, items and story stay as they were. It is separate from [Ultima: Vice & Virtue](https://github.com/RetchERez/Ultima-Vice-and-Virtue), so use one or the other.

**[Download the latest version](https://github.com/RetchERez/Ultima-III-Exodus-NES-Scroll-and-Flicker-Fix/releases/latest)**

## What it fixes

- **Map scrolling:** new terrain is ready before the screen moves, instead of popping in
- **Flicker:** the game no longer hides whole characters when the screen gets busy
- **Overworld glitches:** opening the status screen or a command window no longer corrupts the map
- **Dungeon objects:** ladders and other objects come back after you close the map from a Gem or the Cleric MAP spell

## Installation

1. Get your own unmodified copy of Ultima III: Exodus (USA) with an iNES header, CRC32 AF09AF09
2. Apply the BPS patch with [Flips](https://github.com/Alcaro/Flips/releases); the result has CRC32 F10336E9
3. Turn off the sprite limit in your emulator for the full flicker fix

The emulator needs MMC3 with 8 KB CHR RAM and four-screen memory.

## Good to know

- Walking is slower and windows open more slowly, because the picture work is spread over more frames
- The timed castle escape does not count the extra time
- Old emulator save states do not work; in-game saves do, but back them up first
- Tested in QuickNES and Mesen; a real NES and a full playthrough are not tested yet

Details are in the [readme](readme.txt), the [test report](CP18_Visual_QA.txt) and the [research notes](RESEARCH.txt). `build.py` builds the patched game from your own copy.

---

Unofficial fan project. Ownership, reuse and warranty: [legal notice](LEGAL.md)

*AI-Directed by Retch
