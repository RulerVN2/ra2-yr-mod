"""Mo trinh ve trong Wine tren man hinh ao (Linux), tao ban do on doi moi va bat may chu dieu khien. Danh cho AI / may thu.

    python3 tools/run_editor.py <thu muc editor dung boi make_editor --mcp> <thu muc game co ra2md.mix> [--prefix <wineprefix>] [--display :90]
    python3 tools/run_editor.py --stop [--prefix ...]

Can wine, Xvfb, xdotool. Toa do bam chuot theo man hinh 1280x900 va ban FA2sp HDM 1.5.3.
"""
import argparse, os, subprocess, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import editor_mcp


def env(a):
    return dict(os.environ, DISPLAY=a.display, WINEPREFIX=os.path.abspath(a.prefix), WINEDEBUG='-all',
                WINEDLLOVERRIDES='mscoree,mshtml=;ddraw=n,b')                    # ddraw.dll kem FA2 phai dung ban trong thu muc


def xdo(e, *arg): subprocess.run(['xdotool', *map(str, arg)], env=e, check=True)


def bam(e, x, y, doi=3):
    xdo(e, 'mousemove', x, y); time.sleep(.6); xdo(e, 'mousedown', 1); time.sleep(.2); xdo(e, 'mouseup', 1); time.sleep(doi)


def cho(dieu_kien, giay):
    for _ in range(giay):
        try:
            if dieu_kien(): return True
        except (OSError, ValueError, RuntimeError): pass
        time.sleep(1)
    return False


def main():
    p = argparse.ArgumentParser(); p.add_argument('editor', nargs='?'); p.add_argument('game', nargs='?')
    p.add_argument('--prefix', default='wine-editor'); p.add_argument('--display', default=':90'); p.add_argument('--stop', action='store_true')
    a = p.parse_args(); e = env(a)
    if a.stop: subprocess.run(['wineserver', '-k'], env=e); return
    ed, game = os.path.abspath(a.editor), os.path.abspath(a.game)
    if subprocess.run(['xdotool', 'getmouselocation'], env=e, capture_output=True).returncode:
        subprocess.Popen(['Xvfb', a.display, '-screen', '0', '1280x900x24'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        time.sleep(2)
    ini = os.path.join(ed, 'FinalAlert.ini'); t = open(ini, 'rb').read()
    if b'[TS]' not in t: open(ini, 'wb').write(t + b'\r\n[TS]\r\nExe=Z:' + os.path.join(game, 'ra2md.mix').replace('/', '\\').encode() + b'\r\n')
    open(os.path.join(ed, '_run.bat'), 'wb').write(b'Syringe.exe "FinalAlert2YR.dat"\r\n')      # Syringe doi ten tep trong ngoac kep
    log = os.path.join(ed, 'FA2sp.log')
    if os.path.exists(log): os.remove(log)
    subprocess.Popen(['wine', 'cmd', '/c', '_run.bat'], cwd=ed, env=e, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    if not cho(lambda: 'labels loaded' in open(log, errors='ignore').read(), 240): raise SystemExit('trinh ve khong nap xong, xem ' + log)
    time.sleep(8)
    for x, y in ((19, 52), (757, 516), (758, 533), (759, 548)): bam(e, x, y)    # New > Next > tao moi > 80x80 on doi
    time.sleep(20)
    xdo(e, 'key', 'ctrl+alt+s')                                                 # Lua Script Terminal bat may chu
    if not cho(lambda: editor_mcp.rpc('tools/list', timeout=5), 60): raise SystemExit('may chu dieu khien khong chay (dung make_editor --mcp?)')
    print('san sang:', editor_mcp.URL)


if __name__ == '__main__': main()
