@echo off
rem Mo game kem mod, toan man hinh / starts the game with the mod, full screen.
rem O che do cua so (tham so win) game chi la mot cua so nho nam o goc. Muon chinh co hinh hoac choi cua so thi dung TestClient.bat.
cd /d "%~dp0"
if not exist Syringe.exe ( echo Khong thay Syringe.exe, hay dat file nay canh gamemd.exe / put this file next to gamemd.exe & pause & exit /b 1 )
if exist expandmd50.mix if exist usbdgic.pcx if exist don-file-cu.bat call don-file-cu.bat im
start "" Syringe.exe "gamemd.exe" -LOG
