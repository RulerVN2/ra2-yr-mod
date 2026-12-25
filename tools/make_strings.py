"""Chuoi chu dai cua mod (qua dai cho NOSTR:), ghi ra stringtable50.csf; Ares tu nap stringtable00..99.
Chay: python3 tools/make_strings.py assets/allied/stringtable50.csf
"""
import struct, sys

TEXT = {
    'LoadBrief:EUCoalition': 'One command for all of Europe. Lancers grow deadlier the longer they fire, and Estocs shoot down missiles before they land. Prism Tanks and Grand Cannons strike from long range. Weak in the air.',
    'STT:EUCoalition': 'European Coalition: Lancer, Halberd IFV, Estoc, Prism Trooper, Mirage Tank, Prism Tank, Grand Cannon.',
    'LoadBrief:PCCoalition': 'Trade fleets and high technology from Japan and Korea to the southern seas. Mizuchi tanks swim ashore, Fubuki cars freeze whole columns, and Arashi guns and missile rain do the rest. Slow and costly.',
    'STT:PCCoalition': 'Pacific Coalition: Mizuchi, Tengu, Fubuki, Arashi, Hwarang, Battle Fortress, Black Eagle, Robot Control Center, Missile Command, Cryo Nexus Spire.',
    'LoadBrief:EasternBloc': 'Few soldiers, all of them well trained. Bombardiers break armor from behind a shield, Liquidators poison the ground, and a nuclear truck ends the argument.',
    'STT:EasternBloc': 'Eastern Bastion: Bombardier, Liquidator, Flame Trooper, nuclear truck.',
    'LoadBrief:LatinUnion': 'Cheap, fast and hard to pin down. Firebrands burn garrisons out, light trucks race in to explode, and Terrorists wait where nobody looks.',
    'STT:LatinUnion': 'Latin Union: Firebrand, Desolator, Terrorist, light demolition truck.',
    'Name:DEST': 'Heavy Destroyer', 'Name:CARRIER': 'Aircraft Carrier', 'Name:LCRF': 'Amphibious Transport',
    # de len chuoi tieng Trung va dong nhac do cua bo INI nen; Ares lay tep so lon hon
    'TXT_RELEASE_NOTE': 'RA2 YR Mod - test build',
    'TXT_QUICKSAVE': 'Quick Save', 'TXT_QUICKSAVE_DESC': 'Save the current single player mission.', 'TXT_QUICKSAVE_SUFFIX': '[Quick Save]', 'MSG:NotAvailableInMultiplayer': 'Quick save is not available in multiplayer.',
    'TXT_SAVING_GAME': 'Saving game...', 'TXT_GAME_WAS_SAVED': 'Game saved.', 'TXT_ERROR_SAVING_GAME': 'Error saving game!',
    'TXT_NEXT_IDLE_HARVESTER': 'Next Idle Harvester', 'TXT_NEXT_IDLE_HARVESTER_DESC': 'Select and centre the next idle harvester.',
    'TXT_DUMP_OBJECT_INFO': 'Dump Object Info', 'TXT_DUMP_OBJECT_INFO_DESC': 'Show the state of the selected object.',
    'TXT_DISPLAY_DAMAGE': 'Toggle Damage Numbers', 'TXT_DISPLAY_DAMAGE_DESC': 'Show the damage dealt to units and buildings.',
    'TXT_DIGITAL_DISPLAY': 'Toggle Digital Display', 'TXT_DIGITAL_DISPLAY_DESC': 'Show health and other values as numbers.',
    'TXT_TOGGLE_SW_SIDEBAR': 'Toggle Support Power Bar', 'TXT_TOGGLE_SW_SIDEBAR_DESC': 'Show or hide the support power bar.',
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
