@echo off
rem Mo client thu mod / opens the mod test client. Dat canh gamemd.exe / keep it next to gamemd.exe.
rem Lan dau (va moi khi ma nguon doi) no bien dich _mod_client\TestClient.cs bang bo bien dich co san cua Windows.
rem On first run (and when the source changes) it compiles that file with the compiler that ships with Windows.
cd /d "%~dp0"
if not exist gamemd.exe ( echo Khong thay gamemd.exe. Hay dat TestClient.bat va thu muc _mod_client canh gamemd.exe. & echo gamemd.exe not found. Put TestClient.bat and the _mod_client folder next to it. & pause & exit /b 1 )
if exist expandmd50.mix if exist usbdgic.pcx if exist don-file-cu.bat call don-file-cu.bat im
set "CSC=%WINDIR%\Microsoft.NET\Framework\v4.0.30319\csc.exe"
if not exist "%CSC%" ( echo Khong thay / not found: .NET Framework 4 "%CSC%" & pause & exit /b 1 )
cd _mod_client || ( echo Thieu thu muc / missing folder: _mod_client & pause & exit /b 1 )
if not exist RA2TestClient.exe goto build
fc /b TestClient.cs built.txt >nul 2>nul && goto run
:build
echo Dang bien dich client... / Compiling the client...
"%CSC%" /nologo /codepage:65001 /optimize /target:winexe /out:RA2TestClient.exe /r:System.dll /r:System.Core.dll /r:System.Drawing.dll /r:System.Windows.Forms.dll /r:System.IO.Compression.dll /r:System.IO.Compression.FileSystem.dll TestClient.cs
if errorlevel 1 ( echo Bien dich that bai. Neu client dang mo thi dong no truoc, roi chay lai. & echo Compile failed. If the client is open, close it and run this again. & pause & exit /b 1 )
copy /y TestClient.cs built.txt >nul
:run
start "" RA2TestClient.exe %*
