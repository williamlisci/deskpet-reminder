$ErrorActionPreference = "Stop"

$root = $PSScriptRoot
Set-Location $root

& "$root\venv\Scripts\pyinstaller.exe" --clean --noconfirm "$root\deskpet.spec"
if ($LASTEXITCODE -ne 0) {
    throw "PyInstaller build failed."
}

$iscc = "${env:ProgramFiles}\Inno Setup 7\ISCC.exe"
if (-not (Test-Path $iscc)) {
    throw "Inno Setup 7 compiler was not found at $iscc."
}

& $iscc "$root\installer.iss"
if ($LASTEXITCODE -ne 0) {
    throw "Installer build failed."
}

Write-Host "Built dist\deskpet.exe"
Write-Host "Built installer_output\DeskPet_Setup.exe"
