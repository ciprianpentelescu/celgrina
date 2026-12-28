"""Package Celgrina for Windows x64 after building the release binaries."""
from pathlib import Path
import os, shutil, subprocess, zipfile, hashlib, sys, uuid
from xml.sax.saxutils import quoteattr
root=Path(__file__).resolve().parents[1]
os.chdir(root)
version='0.40.0'
name=f'Celgrina-{version}-Windows-x64'
out=root/'dist'
stage=out/name
stage.mkdir(parents=True,exist_ok=True)
binary=Path(os.environ.get('CARGO_TARGET_DIR',root/'target'))/'release'
for suffix in ('.exe','-cli.exe'):
    shutil.copyfile(binary/('gridcraft'+suffix),stage/('celgrina'+suffix))
    subprocess.run(['strip.exe','--strip-unneeded',str(stage/('celgrina'+suffix))],check=True)
cli=stage/'celgrina-cli.exe'
assert version in subprocess.check_output([cli,'--version'],text=True)
for f in ['LICENSE-APACHE','LICENSE-MIT','NOTICE','ATTRIBUTION.md','README.md']:
    shutil.copyfile(f,stage/f)
fonts=Path(os.environ['CRAFT_FONTS_DIR'])/'fonts'
for f in fonts.glob('*/OFL.txt'):
    shutil.copyfile(f,stage/('OFL-'+f.parent.name+'.txt'))
assert list(stage.glob('OFL-*.txt'))
files=sorted(stage.iterdir())
with zipfile.ZipFile(out/(name+'-portable.zip'),'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for f in files:
        z.write(f,name+'/'+f.name)
upgrade='7E383AB4-528F-4F39-8C45-11C7AC0F3B87'
components=[]
for f in files:
    guid=uuid.uuid5(uuid.UUID(upgrade),f.name)
    cid='C'+guid.hex
    components.append(f'''<Component Id="{cid}" Directory="INSTALLDIR" Guid="{guid}">
      <File Id="F{guid.hex}" Source={quoteattr(str(f))} />
      <RegistryValue Root="HKCU" Key="Software\\Celgrina\\Components" Name="{cid}" Type="integer" Value="1" KeyPath="yes"/>
    </Component>''')
wxs=out/'Celgrina.wxs'
wxs.write_text(f'''<Wix xmlns="http://wixtoolset.org/schemas/v4/wxs">
  <Package Name="Celgrina" Manufacturer="Celgrina contributors" Version="{version}" UpgradeCode="{upgrade}" Scope="perUser" Compressed="yes" Language="1033">
    <MajorUpgrade DowngradeErrorMessage="A newer version of Celgrina is already installed."/>
    <MediaTemplate EmbedCab="yes" CompressionLevel="high"/>
    <Icon Id="Celgrina.ico" SourceFile="assets/app-icon/gridcraft.ico"/>
    <Property Id="ARPPRODUCTICON" Value="Celgrina.ico"/>
    <Property Id="ARPURLINFOABOUT" Value="https://github.com/ciprianpentelescu/celgrina"/>
    <Property Id="ARPURLUPDATEINFO" Value="https://github.com/ciprianpentelescu/celgrina/releases"/>
    <StandardDirectory Id="LocalAppDataFolder">
      <Directory Id="Apps" Name="Programs"><Directory Id="INSTALLDIR" Name="Celgrina"/></Directory>
    </StandardDirectory>
    <StandardDirectory Id="ProgramMenuFolder"/>
    <Feature Id="CelgrinaFeature">
      <ComponentGroupRef Id="AppFiles"/>
    </Feature>
    <ComponentGroup Id="AppFiles">
      {''.join(components)}
      <Component Id="LaunchCelgrina" Directory="ProgramMenuFolder" Guid="78803B76-71E7-417E-BAC6-82DDAE64B5D9">
        <Shortcut Id="Launch" Name="Celgrina" Target="[INSTALLDIR]celgrina.exe" WorkingDirectory="INSTALLDIR" Icon="Celgrina.ico"/>
        <RegistryValue Root="HKCU" Key="Software\\Celgrina" Name="StartMenu" Type="integer" Value="1" KeyPath="yes"/>
      </Component>
    </ComponentGroup>
  </Package>
</Wix>''',encoding='utf8')
msi=out/(name+'.msi')
subprocess.run([*sys.argv[1:],'build',str(wxs),'-arch','x64','-o',str(msi)],check=True)
with (out/'SHA256SUMS.txt').open('w',encoding='ascii',newline='\n') as checks:
    for f in (msi,out/(name+'-portable.zip')):
        checks.write(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name+'\n')
        print(f.name,f.stat().st_size)
