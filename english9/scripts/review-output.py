"""Screenshot the actual CI MP4 and assert duration, frames, silence and decode."""
import json,pathlib,subprocess,os
root=pathlib.Path('output');video=root/'english-9-unit-6-verb-patterns-240s.mp4'
timeline=json.load(open('src/timeline.json'));mode=os.environ.get('RENDER_MODE','preview')
if mode=='render':
 out=root/'video-review';out.mkdir(exist_ok=True)
 for sec in [s for seg in timeline['segments'] for s in seg['previews']]:
  subprocess.run(['ffmpeg','-y','-v','error','-ss',str(sec),'-i',str(video),'-frames:v','1',str(out/f'second-{sec:05.1f}.png')],check=True)
 data=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(video)]));(root/'metadata.json').write_text(json.dumps(data,indent=2))
 v=next(s for s in data['streams'] if s['codec_type']=='video')
 assert v['width']==1920 and v['height']==1080
 assert v['r_frame_rate']=='30/1' and int(v['nb_frames'])==7200
 assert abs(float(data['format']['duration'])-240)<.01
 assert not any(s['codec_type']=='audio' for s in data['streams'])
 subprocess.run(['ffmpeg','-v','error','-i',str(video),'-f','null','-'],check=True)
 folder='video-review';prefix='video-'
else:folder='previews';prefix=''
images=sorted((root/folder).glob('*.png'))
for i in range(0,len(images),16):
 group=images[i:i+16];lst=root/f'sheet-{i//16}.txt'
 lst.write_text(''.join("file '"+str(p.resolve())+"'\nduration 1\n" for p in group))
 subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(lst),'-vf','fps=1,scale=480:270,tile=4x4:padding=12:margin=12:color=0xDBF1E6','-frames:v','1',str(root/f'{prefix}contact-sheet-{i//16+1:02d}.jpg')],check=True)
 lst.unlink()
