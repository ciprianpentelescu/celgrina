$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$stage=Join-Path $root 'dist\Celgrina-0.40.0-Windows-x64'
$msi="$stage.msi"
$exe=Get-Item -LiteralPath "$stage\celgrina.exe"
if ($exe.VersionInfo.ProductName -ne 'Celgrina' -or $exe.VersionInfo.ProductVersion -ne '0.40.0') {throw 'Incorrect Windows app identity'}
$installer=New-Object -ComObject WindowsInstaller.Installer
$db=$installer.OpenDatabase($msi,0)
function Read-CelgrinaRows([string]$sql) {
    $query=$db.OpenView($sql)
    [void]$query.Execute()
    while ($null -ne ($row=$query.Fetch())) { $row.StringData(1) }
    [void]$query.Close()
}
if ((Read-CelgrinaRows "SELECT ``Value`` FROM ``Property`` WHERE ``Property``='ProductName'") -ne 'Celgrina'){throw 'Product name'}
if ((Read-CelgrinaRows "SELECT ``Value`` FROM ``Property`` WHERE ``Property``='ProductVersion'") -ne '0.40.0'){throw 'Version'}
$files=@(Read-CelgrinaRows 'SELECT `FileName` FROM `File`')
$expected=@(Get-ChildItem -LiteralPath $stage -File)
if ($files.Count -ne $expected.Count) {throw 'Unexpected file count'}
foreach ($f in $expected) {
    if ($f.Name -notin ($files | ForEach-Object {($_ -split '\|')[-1]})) {throw "Missing $($f.Name)"}
}
$keys=@(Read-CelgrinaRows 'SELECT `Key` FROM `Registry`')
if ($keys | Where-Object {$_ -notlike 'Software\Celgrina*'}) {throw 'Unexpected registry entry'}
Write-Output "Windows package verified with $($files.Count) files"
