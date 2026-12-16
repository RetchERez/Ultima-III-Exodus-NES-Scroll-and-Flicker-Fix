"""Build the standalone patch locally from a clean source ROM. No ROM is supplied."""
from pathlib import Path
import argparse, json, zlib
p=Path(__file__).resolve().parent
a=argparse.ArgumentParser();a.add_argument('source');a.add_argument('output');args=a.parse_args()
spec=json.loads((p/'build_manifest.json').read_text());raw=Path(args.source).read_bytes()
assert len(raw)==262160 and f'{zlib.crc32(raw):08X}'==spec['source_crc32'],'wrong source ROM'
out=bytearray(raw+b'\xff'*(15*16384)+raw[-16384:])
for group in ('original_edits','extension_edits','fixed_bank_edits'):
 for pos,hexcode in spec[group]:
  data=bytes.fromhex(hexcode);out[pos:pos+len(data)]=data
assert len(out)==spec['target_size'] and f'{zlib.crc32(out):08X}'==spec['target_crc32']
Path(args.output).write_bytes(out)
print('Verified output CRC32',spec['target_crc32'])
