@echo off
rem Cat file roi cua cac ban mod cu vao thu muc _file_cu. Game doc file roi truoc MIX, nen file cu nam canh gamemd.exe se che mat ban moi.
rem Moves loose files of older mod builds into _file_cu. The game reads loose files before MIX files, so old ones would hide the new build.
rem Chi dong vao cac ten co trong _mod_client\file_cu.txt, khong xoa gi. / Only touches names in that list, deletes nothing.
cd /d "%~dp0"
if not exist expandmd50.mix ( echo Khong thay expandmd50.mix, chua cat gi. Hay chep het goi mod vao canh gamemd.exe truoc. & echo expandmd50.mix not found, nothing was moved. & goto het )
if not exist _mod_client\file_cu.txt ( echo Thieu / missing: _mod_client\file_cu.txt & goto het )
if not exist _file_cu mkdir _file_cu
echo Dang cat file roi cu... / Moving old loose files...
for /f "usebackq delims=" %%f in ("_mod_client\file_cu.txt") do if exist "%%f" move /y "%%f" "_file_cu\" >nul
if exist usbdgic.pcx ( echo Con file chua cat duoc. Hay dong game roi chay lai. & echo Some files could not be moved. Close the game and run this again. & goto het )
echo Xong: file roi cu nam trong thu muc _file_cu. Choi thu thay on thi xoa thu muc do cung duoc.
echo Done: old loose files are in _file_cu. You can delete that folder once the game runs fine.
:het
if not "%1"=="im" pause
