"""Runner-only: pinned OFL fonts with Vietnamese coverage; no audio dependencies."""
import json,pathlib,urllib.request
from fontTools.ttLib import TTFont
root=pathlib.Path(__file__).resolve().parents[1]
fonts=root/'public/fonts';fonts.mkdir(parents=True,exist_ok=True)
commit='d50d12f162efc7bde4ce60f64b03949c56c9f317'
base=f'https://raw.githubusercontent.com/google/fonts/{commit}/ofl/'
files={'AlfaSlabOne-Regular.ttf':'alfaslabone/AlfaSlabOne-Regular.ttf','MomoTrustDisplay-Regular.ttf':'momotrustdisplay/MomoTrustDisplay-Regular.ttf'}
for weight,name in [('400','Regular'),('500','Medium'),('600','SemiBold'),('700','Bold')]:files[f'Prompt-{weight}.ttf']=f'prompt/Prompt-{name}.ttf'
sample='Nhóm động từ • chủ ngữ • tân ngữ • phủ định • khuyến khích • nguyên mẫu • ĐÚNG SAI • Ắ Ằ Ẳ Ẵ Ặ Ế Ề Ể Ễ Ệ Ớ Ờ Ở Ỡ Ợ Ứ Ừ Ử Ữ Ự đ · “English”'
for name,path in files.items():
 urllib.request.urlretrieve(base+path,fonts/name)
 cmap=TTFont(fonts/name).getBestCmap()
 missing=sorted({c for c in sample if not c.isspace() and ord(c) not in cmap})
 if missing:raise RuntimeError(f'{name}: missing glyphs {missing}')
for family in ['alfaslabone','momotrustdisplay','prompt']:urllib.request.urlretrieve(base+family+'/OFL.txt',fonts/(family+'-OFL.txt'))
(fonts/'source.json').write_text(json.dumps({'repository':'google/fonts','commit':commit,'files':files,'glyph_test':sample},ensure_ascii=False,indent=2))
