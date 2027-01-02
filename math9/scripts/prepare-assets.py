"""CI only: official Vietnamese fonts only. Version 2 has no audio or TTS."""
import json, pathlib, urllib.request
ROOT=pathlib.Path(__file__).resolve().parents[1]
public=ROOT/'public'
fonts=public/'fonts'; fonts.mkdir(parents=True,exist_ok=True)
font_commit=json.load(urllib.request.urlopen('https://api.github.com/repos/google/fonts/commits/main'))['sha']
base=f'https://raw.githubusercontent.com/google/fonts/{font_commit}/ofl/'
paths={'AlfaSlabOne-Regular.ttf':'alfaslabone/AlfaSlabOne-Regular.ttf','MomoTrustDisplay-Regular.ttf':'momotrustdisplay/MomoTrustDisplay-Regular.ttf'}
for weight,name in [('400','Regular'),('500','Medium'),('600','SemiBold'),('700','Bold')]: paths[f'Prompt-{weight}.ttf']=f'prompt/Prompt-{name}.ttf'
from fontTools.ttLib import TTFont
sample='Căn bậc hai • bất phương trình • bình phương • giá trị tuyệt đối • đổi chiều dấu • nghiệm kép • Delta phẩy • Ắ Ằ Ẳ Ẵ Ặ Ế Ề Ể Ễ Ệ Ớ Ờ Ở Ỡ Ợ Ứ Ừ Ử Ữ Ự đ'
for name,path in paths.items():
    urllib.request.urlretrieve(base+path,fonts/name)
    cmap=TTFont(fonts/name).getBestCmap()
    missing=sorted({c for c in sample if not c.isspace() and ord(c) not in cmap})
    if missing: raise RuntimeError(f'{name} missing Vietnamese glyphs: {missing}')
for family in ['alfaslabone','momotrustdisplay','prompt']:
    urllib.request.urlretrieve(base+family+'/OFL.txt',fonts/(family+'-OFL.txt'))
(fonts/'source.json').write_text(json.dumps({'repository':'google/fonts','commit':font_commit,'files':paths,'glyph_test':sample},ensure_ascii=False,indent=2))
