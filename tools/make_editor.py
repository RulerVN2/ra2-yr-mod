"""Bien ban FA2sp (FinalAlert 2) cau hinh cho Mental Omega thanh trinh ve ban do cua mod.

    python3 tools/make_editor.py <FA2sp .zip hoac thu muc> <thu muc dist cua pack_mod> <thu muc ra> [--mcp]

Chep trinh ve, bo phan Mental Omega va du lieu rieng cua may nguoi dung (lich su tep, log, sao luu), them du lieu mod
(ModData/*.mix lay tu dist/release) va khai bao nen LAT cua mod. Khong sua chuong trinh. Chuong trinh FA2/FA2sp khong nam trong repo.
May chu dieu khien (MCP, cho AI) mac dinh TAT: no chap nhan yeu cau tu moi nguon. --mcp bat no, chi dung tren may thu rieng.
"""
import json, os, re, shutil, sys, tempfile, zipfile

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


def mo_nguon(nguon):
    """giai nen bang zipfile (unzip o locale C lam vo ten tieng Trung); tra ve thu muc chua FinalAlert2YR.dat"""
    if os.path.isfile(nguon):
        tam = tempfile.mkdtemp(); zipfile.ZipFile(nguon).extractall(tam); nguon = tam
    for d, _, files in os.walk(nguon):
        if 'FinalAlert2YR.dat' in files: return d
    raise SystemExit('khong thay FinalAlert2YR.dat trong ' + nguon)


def dat_mcp(ra, bat):
    p = os.path.join(ra, 'FAData.ini'); b = open(p, 'rb').read()
    b, n = re.subn(rb'(?m)^MCP\.Enable=\w+', b'MCP.Enable=' + (b'true' if bat else b'false'), b)
    if not n: raise SystemExit('khong thay MCP.Enable trong FAData.ini')
    open(p, 'wb').write(b)


def doi_ten_script(ra):
    """ten script tieng Trung -> tieng Viet khong dau (ban ANSI khong hien duoc chu Trung)"""
    ten = json.load(open(os.path.join(ROOT, 'editor', 'script_names.json'), encoding='utf8'))
    d = os.path.join(ra, 'Scripts')
    for goc, moi in ten.items():
        if os.path.isfile(os.path.join(d, goc)): os.rename(os.path.join(d, goc), os.path.join(d, moi))


def main(argv):
    mcp = '--mcp' in argv
    nguon, dist, ra = [a for a in argv if a != '--mcp']
    if os.path.exists(ra): raise SystemExit(ra + ' da co, chon thu muc khac')
    nguon = mo_nguon(nguon)

    def loai(d, names): return [n for n in names if BO.search(n) or (os.path.isdir(os.path.join(d, n)) and n.lower() in BO_THU_MUC)]
    shutil.copytree(nguon, ra, ignore=loai)
    for f in os.listdir(ra): os.chmod(os.path.join(ra, f), 0o755)
    bo_dong(os.path.join(ra, 'FAData.ini'), rb'^\d+=\S*_MO\.ini')
    bo_dong(os.path.join(ra, 'FALanguage.ini'), rb'^\d+=\S*_MO\.ini')
    dat_mcp(ra, mcp); doi_ten_script(ra)
    if mcp: shutil.copytree(os.path.join(nguon, 'mcp'), os.path.join(ra, 'mcp'))
    shutil.copy(os.path.join(ROOT, 'editor', 'roce.lua'), os.path.join(ra, 'Scripts', '.roce_lib.lua'))
    os.makedirs(os.path.join(ra, 'ModData'))
    for a, b in MIX: shutil.copy(os.path.join(dist, 'release', b), os.path.join(ra, 'ModData', a))
    ini = open(os.path.join(dist, 'dev', 'temperatmd.ini'), encoding='latin1').read()
    open(os.path.join(ra, 'FAData_Customized.ini'), 'wb').write(customized(ini).encode('ascii'))
    open(os.path.join(ra, 'FinalAlert.ini'), 'wb').write(b'[FinalSun]\r\nLanguage=English\r\nLanguageSP=English\r\nFileSearchLikeTS=yes\r\n\r\n[Options]\r\nSkipTipsOfTheDay=yes\r\n')
    shutil.copy(os.path.join(ROOT, 'launcher', 'EDITOR_README.txt'), os.path.join(ra, 'DOC-TRUOC.txt'))


if __name__ == '__main__': main(sys.argv[1:])
