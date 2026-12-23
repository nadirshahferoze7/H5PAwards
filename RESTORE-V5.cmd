@echo off
setlocal
pushd "%~dp0" || exit /b 1
set "name=Patient_Journey_4_Acts_v5.h5p"
set "out=dist\downloads\%name%"
set "part=recovery\%name%"
set "tempfile=%out%.%RANDOM%.tmp"
if exist "%out%" goto check
copy /b "%part%.001"+"%part%.002" "%tempfile%" >nul || goto fail
powershell.exe -NoProfile -Command "if ((Get-FileHash -LiteralPath $env:tempfile -Algorithm SHA256 -ErrorAction Stop).Hash -ne '02d9be25b76278163202f07492623fec6b3edc50d8e098575da008d1d3d9e3f0') {exit 1}" || goto fail
move /-Y "%tempfile%" "%out%" >nul || goto fail
:check
powershell.exe -NoProfile -Command "if ((Get-FileHash -LiteralPath $env:out -Algorithm SHA256 -ErrorAction Stop).Hash -ne '02d9be25b76278163202f07492623fec6b3edc50d8e098575da008d1d3d9e3f0') {exit 1}" || goto fail
echo Verified %out%
explorer.exe /select,"%CD%\%out%"
popd
exit /b 0
:fail
if exist "%tempfile%" del "%tempfile%"
echo Cannot verify the full export. Extract the entire GitHub ZIP into a new folder and try again.
pause
popd
exit /b 1
