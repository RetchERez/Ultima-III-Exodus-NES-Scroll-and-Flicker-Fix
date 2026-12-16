ULTIMA III: EXODUS NES SCROLL & FLICKER FIX v1.0
By RetchERezzed
PRIVATE EMULATOR EDITION

Standalone visual fix for the original USA NES game. It is not Vice & Virtue.

FEATURES
- Full 256x240 viewport: separate video pages replace the inherited vertical
  terrain alias. Incoming terrain is prepared before smooth scrolling.
- Horizontal movement, command windows and the STATUS screen use the
  matching video page.
- Removes the original artificial whole-actor overflow blanking.
- Repairs the original missing dungeon-object sprites after closing the
  map displayed by a Gem or the Cleric MAP spell.
- Preserves original maps, artwork, text, music, rules, items and story.
- The native timed castle escape does not consume time during the additional
  renderer preparation. No changes to the original card puzzle or ending.

INSTALLATION
Apply the included BPS to a personally obtained clean, headered USA NES ROM.
Source CRC32: AF09AF09
Source size: 262160 bytes
Output CRC32: 70046DCA
Output size: 524304 bytes
Output SHA256: 7e2d4ff4589d52e35ebb22ebcfba95fbdac438f676682bb5f3ae91ac7ffe8866
BPS SHA256: f9ffc368734b8e03754931e2268ec79f558aff986177a54078c6608e8adbdf43
Do not stack with Vice & Virtue or another hack.

REQUIREMENTS AND LIMITATIONS
Use an emulator compatible with MMC3/mapper 4, 8 KB CHR RAM, battery SRAM
and four-screen nametable memory. Disable the eight-sprites-per-scanline
limit (use an extended/unlimited sprite setting) for the full flicker fix.
A real NES has a fixed eight-sprite-per-scanline limit. This release is not
a physical-cartridge compatibility claim. The mapper was converted and
PRG expanded from 256 KB to 512 KB to accommodate the renderer.
Movement still animates in native 16-pixel smooth steps, but additional
terrain preparation makes walking slower. The new escape-timer compensation
excludes preparation frames. Unmodified game data is preserved, not exact
real-time timing. Old emulator save states are not compatible; back up
battery saves and use native in-game saves.

TESTED
QuickNES: native battery reload, north/south surface routes, mixed-direction
Royal City entry and traversal, command menu after vertical scrolling, STATUS
screen and return to field. The final exact build traversed six tiles north and six south from the
native loaded checkpoint without an interruption. Prior renderer testing
checked all 16 frames of each vertical transition for edge artifacts.
Controlled sprite sampling with extended sprite limit: 162/291 samples on
clean original showed missing party-quadrant source/draw entries; 1/730 on
candidate, during town initialization while queue pending. This is not a
claim that every possible sprite flicker is eliminated on all hardware.
Mesen: native original-game final puzzle from a genuine earned checkpoint,
four correct cards, timed castle escape, ending, and all 168 credit lines.
No uninterrupted new-game-to-credits standalone playthrough or physical
hardware test performed. Private target, no public distribution yet.

DUNGEON MAP FIX
Reproduced the bug in the original ROM. Both the Gem and the 55-MP Cleric
MAP spell cleared all 15 visible ladder sprite records on map return.
The fixed version restores all 15 and the entire dungeon viewport
pixel-identically; MP and Gem consumption remain native. Mesen independently
confirmed map display, redraw, and a subsequent native turn. Controlled
battery inventory was used. No third-party ROM-hack code was copied.

No ROM, BIOS, emulator, or original game assets are included in the ZIP.
