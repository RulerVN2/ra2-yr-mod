"""Chuoi chu dai cua mod (qua dai cho NOSTR:), ghi ra stringtable50.csf; Ares tu nap stringtable00..99.
Chay: python3 tools/make_strings.py assets/allied/stringtable50.csf
"""
import struct, sys

TEXT = {
    'LoadBrief:EUCoalition': 'One command for all of Europe. Mirage Tanks ambush from cover while Prism Troopers, Prism Tanks and Grand Cannons strike from long range. Weak in the air.',
    'STT:EUCoalition': 'European Coalition: Prism Trooper, Mirage Tank, Prism Tank, Arbalest, Sniper, Grand Cannon.',
}

def csf(d):
    """CSF ban 3; ngon ngu -1 de Ares nap voi moi ban game"""
    o = struct.pack('<4s4Ii', b' FSC', 3, len(d), len(d), 0, -1)
    for k, v in d.items(): o += b' LBL' + struct.pack('<2I', 1, len(k)) + k.encode('ascii') + b' RTS' + struct.pack('<I', len(v)) + bytes(255 - c for c in v.encode('utf-16le'))
    return o

def read(b):
    n, = struct.unpack_from('<I', b, 8); o, d = 24, {}
    for _ in range(n):
        assert b[o:o + 4] == b' LBL'; _, l = struct.unpack_from('<2I', b, o + 4); k = b[o + 12:o + 12 + l].decode(); o += 12 + l; assert b[o:o + 4] == b' RTS'; m, = struct.unpack_from('<I', b, o + 4); d[k] = bytes(255 - c for c in b[o + 8:o + 8 + 2 * m]).decode('utf-16le'); o += 8 + 2 * m
    assert o == len(b); return d

if __name__ == '__main__': open(sys.argv[1], 'wb').write(csf(TEXT))
