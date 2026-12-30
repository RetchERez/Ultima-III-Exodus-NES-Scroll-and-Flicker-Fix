ULTIMA III: EXODUS NES VISUAL FIXES v1.0
By RetchERezzed
EMULATOR EDITION

Standalone visual fix for the original USA NES game. It is not Vice & Virtue.

FEATURES
- Full 256x240 viewport: separate video pages replace the inherited vertical
  terrain alias. Incoming terrain is prepared before smooth scrolling.
- Horizontal movement, command windows and the STATUS screen use the
  matching video page.
- Removes the original artificial whole-actor overflow blanking.
- Fixes late video writes that corrupted the overworld during status and
  command-window drawing, and affected certain dialogue redraws.
- Repairs the original missing dungeon-object sprites after closing the
  map displayed by a Gem or the Cleric MAP spell.
- Preserves original maps, artwork, text, music, rules, items and story.
- The native timed castle escape does not consume time during the additional
  renderer preparation. No changes to the original card puzzle or ending.

INSTALLATION
Apply the included BPS to a personally obtained clean, headered USA NES ROM.
Source CRC32: AF09AF09
Source size: 262160 bytes
Output CRC32: F10336E9
Output size: 524304 bytes
Output SHA256: 24edb55fde38df6571cc14880cf5113e54d8fedc540901a457a75c07e0d2f06f
BPS SHA256: f786e857ece0cc32b46064ffea1e6919848ddf09706adae3731df1d94a06cd33
Do not stack with Vice & Virtue or another hack.

REQUIREMENTS AND LIMITATIONS
Use an emulator compatible with MMC3/mapper 4, 8 KB CHR RAM, battery SRAM
and four-screen nametable memory. Disable the eight-sprites-per-scanline
limit (use an extended/unlimited sprite setting) for the full flicker fix.
A real NES has a fixed eight-sprite-per-scanline limit. This release is not
a physical-cartridge compatibility claim. The mapper was converted and
PRG expanded from 256 KB to 512 KB to accommodate the renderer.
Movement still animates in native 16-pixel smooth steps, but additional
terrain preparation makes walking slower. Windows also reveal progressively
more slowly because native video updates are split across additional frames. The new escape-timer compensation
excludes preparation frames. Unmodified game data is preserved, not exact
real-time timing. Old emulator save states are not compatible; back up
battery saves and use native in-game saves.

TESTED ON EXACT F10336E9 BUILD
QuickNES: earned native battery reload; six-tile north and south routes;
manual overworld menu open and close; Royal City entry and traversal.
The preceding release caused severe terrain corruption during status
drawing. Its worst adjacent-frame terrain differences outside the menu
were 15,777 and 16,630 pixels; this build measured at most 436 and 312
pixels on the tested stationary north/menu and south/status traces.
Native Gem and Cleric MAP spell both preserve all 15 visible ladder
sprite records, with identical dungeon viewport before and after return
and unchanged 1-Gem/55-MP cost (controlled inventory fixtures).
Mesen: original-game four-Card puzzle from an earned altar checkpoint,
timed escape, native ending and all 168 credit lines. Independent dungeon
trace verified Gem return and turning. Broader timing coverage on the
shared Vice & Virtue renderer is documented in the CP18 QA report.
This is not exhaustive: every menu combination, campaign route, and
physical cartridge remains unverified. Normal black loading transitions
and progressive window drawing are retained, not bugs.

No ROM, BIOS, emulator, or original game assets are included in the ZIP.
