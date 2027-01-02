"""Bien ban FA2sp (FinalAlert 2) cau hinh cho Mental Omega thanh trinh ve ban do cua mod.

    python3 tools/make_editor.py <thu muc FA2sp da giai nen> <thu muc dist cua pack_mod> <thu muc ra>

Chep trinh ve, bo phan Mental Omega va du lieu rieng cua may nguoi dung (lich su tep, log, sao luu), them du lieu mod
(ModData/*.mix lay tu dist/release) va khai bao nen LAT cua mod. Khong sua chuong trinh. Chuong trinh FA2/FA2sp khong nam trong repo.
"""
import os, re, shutil, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BO = re.compile(r'(?i)(_MO(\.|_)|mo\.ini$|\.log$|\.old$|\.bak$|\.pdb$|log\.txt$|_Customized\.ini$|^FinalAlert\.ini$)')     # ten tep bo
BO_THU_MUC = {'autosaves', 'crashbackups', 'debug', 'mcp'}
MIX = (('roce_ini.mix', 'expandmd51.mix'), ('roce_art.mix', 'expandmd50.mix'))


def sets(ini):
    """{SetName: so bo} cua temperatmd.ini"""
    return {m[2]: int(m[1]) for m in re.finditer(r'(?ms)^\[TileSet(\d{4})\]\s*?\n(?:(?!^\[).)*?^SetName\s*=\s*([^\r\n;]*?)\s*$', ini)}


def customized(ini):
    so = sets(ini); nhom = []; khoa = []
    for i, ten in enumerate(n for n in so if n.startswith('ROCE ') and n + ' Edges' in so):
        k = 'TXRoce' + re.sub(r'\W', '', ten[5:])
        nhom.append(f'{10 + i}=TEMPERATE,{k},{k}LAT'); khoa += [f'{k}={so[ten]}', f'{k}LAT={so[ten + " Edges"]}']
    return '\r\n'.join(['; Rise mod: tu sinh boi tools/make_editor.py', '[ExtConfigs]', 'ExtendedValidationAres=true', '',
                        '; du lieu mod de len du lieu game (dong dau uu tien nhat)', '[ExtraMixes]'] + [f'ModData\\{a}=yes' for a, _ in MIX]
                       + ['', '[LATGroups]'] + nhom + ['', '[LATSettings]'] + khoa) + '\r\n'


def bo_dong(path, mau):
    b = open(path, 'rb').read()
    open(path, 'wb').write(b''.join(l for l in b.splitlines(True) if not re.match(mau, l)))


def main(argv):
    nguon, dist, ra = argv
    if os.path.exists(ra): raise SystemExit(ra + ' da co, chon thu muc khac')
    if not os.path.isfile(os.path.join(nguon, 'FinalAlert2YR.dat')): raise SystemExit('khong thay FinalAlert2YR.dat trong ' + nguon)

    def loai(d, names): return [n for n in names if BO.search(n) or (os.path.isdir(os.path.join(d, n)) and n.lower() in BO_THU_MUC)]
    shutil.copytree(nguon, ra, ignore=loai)
    for f in os.listdir(ra): os.chmod(os.path.join(ra, f), 0o755)
    bo_dong(os.path.join(ra, 'FAData.ini'), rb'^\d+=\S*_MO\.ini')
    bo_dong(os.path.join(ra, 'FALanguage.ini'), rb'^\d+=\S*_MO\.ini')
    os.makedirs(os.path.join(ra, 'ModData'))
    for a, b in MIX: shutil.copy(os.path.join(dist, 'release', b), os.path.join(ra, 'ModData', a))
    ini = open(os.path.join(dist, 'dev', 'temperatmd.ini'), encoding='latin1').read()
    open(os.path.join(ra, 'FAData_Customized.ini'), 'wb').write(customized(ini).encode('ascii'))
    open(os.path.join(ra, 'FinalAlert.ini'), 'wb').write(b'[FinalSun]\r\nLanguage=English\r\nLanguageSP=English\r\nFileSearchLikeTS=yes\r\n\r\n[Options]\r\nSkipTipsOfTheDay=yes\r\n')
    shutil.copy(os.path.join(ROOT, 'launcher', 'EDITOR_README.txt'), os.path.join(ra, 'DOC-TRUOC.txt'))


if __name__ == '__main__': main(sys.argv[1:])
