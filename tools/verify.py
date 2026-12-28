"""Verify the ZIP, checksum manifest, app identity and Romanian PDF output.
Run on Windows with Python and PyMuPDF. Pass a path to Lato-Regular.ttf (OFL).
"""
from pathlib import Path
import fitz,hashlib,json,os,subprocess,sys,tempfile,zipfile
out=Path(__file__).resolve().parents[1]/'dist'
for line in (out/'SHA256SUMS.txt').read_text().splitlines():
    digest,name=line.split('  ')
    assert hashlib.sha256((out/name).read_bytes()).hexdigest()==digest
archive=out/'Celgrina-0.40.0-Windows-x64-portable.zip'
with tempfile.TemporaryDirectory() as temp:
    w=Path(temp)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        z.extractall(w)
    app=w/'Celgrina-0.40.0-Windows-x64'
    cli=app/'celgrina-cli.exe'
    env=dict(os.environ,GRIDCRAFT_NO_PREFS='1',GRIDCRAFT_PDF_FONT_DIR=str(w/'fonts'))
    for binary in [cli,app/'celgrina.exe']:
        result=subprocess.run([binary,'--version'],cwd=app,env=env,capture_output=True,timeout=40,check=True)
        version=result.stdout.decode().strip()
        print(binary.name,version)
        if binary==cli or version:
            assert 'celgrina' in version.lower() and '0.40.0' in version
    font=Path(sys.argv[1]).resolve()
    linked=w/'fonts'/'nested'/'font.ttf'
    linked.parent.mkdir(parents=True)
    linked.write_bytes(font.read_bytes())
    pdf=w/'export.pdf'
    text='ăâîșț ĂÂÎȘȚ'
    commands=[('home.columnWidth',dict(cols='A:A',width=450)),('cell.set',dict(cell='A1',input=text)),('home.fontName',dict(range='A1',name='Lato')),('file.exportPdf',dict(path=str(pdf)))]
    script=w/'export.jsonl'
    script.write_text(''.join(f'{name}={json.dumps(args)}\n' for name,args in commands),encoding='ascii')
    subprocess.run([cli,'run','--script',script,'--quiet'],env=env,cwd=app,check=True,timeout=60)
    with fitz.open(pdf) as doc:
        assert len(doc)==1 and doc[0].get_text().strip()==text
        embedded=[f for f in doc[0].get_fonts() if f[2]=='Type0' and doc.extract_font(f[0])[3]==font.read_bytes()]
        assert embedded
        assert any(embedded[0][3]==s['font'] and s['text']==text for b in doc[0].get_text('dict')['blocks'] for line in b.get('lines',[]) for s in line['spans'])
        print('PDF round trip and embedded Lato verified',ascii(text))
