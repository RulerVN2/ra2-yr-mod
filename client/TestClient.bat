@echo off
rem Mo client thu mod. Dat file nay canh gamemd.exe.
rem Lan dau (va moi khi ma nguon doi) no bien dich _mod_client\TestClient.cs bang bo bien dich co san cua Windows.
cd /d "%~dp0"
if not exist gamemd.exe ( echo Khong thay gamemd.exe. Hay dat TestClient.bat va thu muc _mod_client canh gamemd.exe. & pause & exit /b 1 )
set "CSC=%WINDIR%\Microsoft.NET\Framework\v4.0.30319\csc.exe"
if not exist "%CSC%" ( echo Khong thay .NET Framework 4: "%CSC%" & pause & exit /b 1 )
cd _mod_client || ( echo Thieu thu muc _mod_client. & pause & exit /b 1 )
if not exist RA2TestClient.exe goto build
fc /b TestClient.cs built.txt >nul 2>nul && goto run
:build
echo Dang bien dich client...
"%CSC%" /nologo /codepage:65001 /optimize /target:winexe /out:RA2TestClient.exe /r:System.dll /r:System.Core.dll /r:System.Drawing.dll /r:System.Windows.Forms.dll /r:System.IO.Compression.dll /r:System.IO.Compression.FileSystem.dll TestClient.cs
if errorlevel 1 ( echo Bien dich that bai. Neu client dang mo thi dong no truoc, roi chay lai. & pause & exit /b 1 )
copy /y TestClient.cs built.txt >nul
:run
start "" RA2TestClient.exe
