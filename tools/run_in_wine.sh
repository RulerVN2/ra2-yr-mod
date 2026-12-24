#!/bin/bash
# Chay game that trong may ao Linux (Wine + man hinh ao) va chup hinh lien tuc.
# Dung:  bash tools/run_in_wine.sh <thu muc game> <thu muc anh> [so giay=45] [cach may giay=3]
# Thu muc game: ban Yuri's Revenge cua nguoi dung, co san Syringe.exe, spawn.ini, spawnmap.ini,
# va ddraw.dll la cnc-ddraw (ddraw.ini: renderer=gdi, windowed=true). Xem docs/AUTO_TEST.md.
set -u
G=$(realpath "$1"); mkdir -p "$2"; O=$(realpath "$2"); T=${3:-45}; N=${4:-3}
P=${WINE_THU:-$O/wine}; mkdir -p /run/user/0; chmod 700 /run/user/0          # thieu thu muc nay Wine vang ngay
export DISPLAY=${MAN_HINH:-:78} WINEPREFIX=$P WINEDEBUG=-all WINEDLLOVERRIDES="mscoree,mshtml=;binkw32=n;ddraw=n"
pids=()
if ! xdpyinfo >/dev/null 2>&1; then
  Xvfb "$DISPLAY" -screen 0 1024x768x24 >/dev/null 2>&1 & pids+=($!); sleep 1
  openbox >/dev/null 2>&1 & pids+=($!); sleep 1                              # game can cua so duoc kich hoat
fi
[ -d "$P/drive_c" ] || { mkdir -p "$P"; timeout 100 wineboot -i >/dev/null 2>&1; }
rm -f "$P/dosdevices/z:"; ln -sfn "$G" "$P/drive_c/game"                      # game khong thay o dia cua may
printf '@echo off\r\ncd /d C:\\game\r\nSyringe.exe "gamemd.exe" -SPAWN -LOG\r\n' > "$G/_chay.bat"
rm -f "$G/except.txt"; t0=$(date +%s); kq=0
(cd "$G" && timeout $((T+8)) wine cmd /c 'C:\game\_chay.bat' >/dev/null 2>&1) & g=$!
while [ $(($(date +%s)-t0)) -lt "$T" ]; do
  sleep "$N"; s=$(($(date +%s)-t0)); import -window root "$O/$(printf %03d $s).png" 2>/dev/null
  if [ -e "$G/except.txt" ]; then echo "VANG o giay $s: $(grep -m1 'Exception occurred' "$G/except.txt")"; kq=1; break; fi
done
[ $kq = 0 ] && echo "Chay du $T giay, khong vang"
wineserver -k; wait $g 2>/dev/null; rm -f "$G/_chay.bat"
[ ${#pids[@]} -gt 0 ] && kill "${pids[@]}" 2>/dev/null
exit $kq
