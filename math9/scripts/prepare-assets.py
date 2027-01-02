"""CI only: official Vietnamese fonts and segmented narration."""
import asyncio, json, pathlib, subprocess, urllib.request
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
audio=public/'audio'; audio.mkdir(parents=True,exist_ok=True)
segments=[
(6,'Ba lỗi Toán lớp chín rất dễ mất điểm. Cùng sửa từ bản chất nhé!'),
(9.5,'Lỗi một: lấy căn của bình phương rồi bỏ luôn dấu giá trị tuyệt đối. Đúng phải là giá trị tuyệt đối của toàn bộ biểu thức bên trong.'),
(9.5,'Ví dụ, hai trừ năm bằng âm ba. Căn của âm ba bình phương bằng giá trị tuyệt đối của âm ba, tức là ba. Căn bậc hai luôn không âm.'),
(10,'Lỗi hai: đổi chiều dấu khi chuyển vế. Chuyển vế chỉ đổi dấu hạng tử, vẫn giữ chiều bất phương trình. Quy tắc này đúng với cả bốn dấu.'),
(12,'Chỉ khi nhân hoặc chia hai vế với số âm, ta mới đảo chiều dấu. Âm hai x cộng ba lớn hơn hoặc bằng bảy, suy ra âm hai x lớn hơn hoặc bằng bốn. Chia cho âm hai: x nhỏ hơn hoặc bằng âm hai.'),
(11,'Lỗi ba: trộn Delta phẩy với Delta thường. Đặt b phẩy bằng b chia hai. Dùng Delta phẩy thì tử có âm b phẩy, mẫu là a. Đừng dùng mẫu hai a.'),
(11,'Với x bình phương trừ sáu x cộng tám bằng không: b phẩy bằng âm ba, Delta phẩy bằng một. Thế đúng công thức: x bằng ba cộng trừ một, chia một. Hai nghiệm là bốn và hai.'),
(6,'Nhớ ba điều: căn thức có giá trị tuyệt đối; chia số âm đảo chiều; Delta phẩy đi đúng công thức.')]
async def synth(i,text):
    import edge_tts
    await asyncio.wait_for(edge_tts.Communicate(text,'vi-VN-HoaiMyNeural',rate='+8%').save(str(audio/f'{i}-raw.mp3')),timeout=30)
manifest=[]
for i,(duration,text) in enumerate(segments):
    raw=audio/f'{i}-raw.mp3'; engine='vi-VN-HoaiMyNeural'
    try: asyncio.run(synth(i,text))
    except Exception as error:
        print('Neural speech unavailable; using Vietnamese Google TTS.',type(error).__name__)
        from gtts import gTTS
        gTTS(text,lang='vi').save(str(raw)); engine='gTTS-vi'
    length=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(raw)]))
    speed=max(1,length/(duration-.35))
    if speed>1.65: raise RuntimeError(f'Narration segment {i} too dense: {length}s / {duration}s')
    subprocess.run(['ffmpeg','-y','-v','error','-i',str(raw),'-af',f'atempo={speed},loudnorm=I=-16:TP=-1.5:LRA=11,apad','-t',str(duration),'-ar','48000','-b:a','192k',str(audio/f'{i}.mp3')],check=True)
    raw.unlink(); manifest.append({'segment':i,'duration':duration,'source_duration':length,'speed':speed,'engine':engine,'text':text})
(audio/'narration.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
