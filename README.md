# Ultima III: Exodus NES Scroll & Flicker Fix v1.0

**By RetchERezzed | Private emulator edition**

[Download BPS and readme ZIP](Ultima_III_Exodus_NES_Scroll_and_Flicker_Fix_v1.0.zip)

Standalone patch for the original USA NES game. See [readme.txt](readme.txt) for installation and test scope; see [RESEARCH.txt](RESEARCH.txt) for the independent comparison to Remastered v2.06.

Standalone visual fix for the original USA NES game. It is not Vice & Virtue.

FEATURES
- Full 256x240 viewport: separate video pages replace the inherited vertical
  terrain alias. Incoming terrain is prepared before smooth scrolling.
- Horizontal movement, command windows and the STATUS screen use the
  matching video page.
- Removes the original artificial whole-actor overflow blanking.
- Preserves original maps, artwork, text, music, rules, items and story.
- The native timed castle escape does not consume time during the additional
  renderer preparation. No changes to the original card puzzle or ending.

INSTALLATION
Apply the included BPS to a personally obtained clean, headered USA NES ROM.
Source CRC32: AF09AF09
Source size: 262160 bytes
Output CRC32: 3F988E3A
Output size: 524304 bytes
Output SHA256: 7b099b579252a533b2e128ff89b1aa122b88a79203eac6943a23a8b45b81442d
BPS SHA256: 75c7aaa249fd66e2aeef562c82397ce94a5a6afc6e9e9bfe171a1e81e9b00a74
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
screen and return to field. A hostile encounter interrupted the southern
route after two verified full-screen south transitions (both zero unexpected
top/bottom edge pixels). All 16 frames of each transition were checked.
Controlled sprite sampling with extended sprite limit: 162/291 samples on
clean original showed missing party-quadrant source/draw entries; 1/730 on
candidate, during town initialization while queue pending. This is not a
claim that every possible sprite flicker is eliminated on all hardware.
Mesen: native original-game final puzzle from a genuine earned checkpoint,
four correct cards, timed castle escape, ending, and all 168 credit lines.
No uninterrupted new-game-to-credits standalone playthrough or physical
hardware test performed. Private target, no public distribution yet.

KNOWN SEPARATE ORIGINAL BUG
Remastered v2.06 documents dungeon sprites disappearing after viewing a
dungeon map through a gem or Cleric MAP spell. This separate bug has not
been specifically verified or fixed by this release.

No ROM, BIOS, emulator, or original game assets are included in the ZIP.
