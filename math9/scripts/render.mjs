import {bundle} from '@remotion/bundler';
import {ensureBrowser,selectComposition,renderStill,renderMedia} from '@remotion/renderer';
import fs from 'node:fs';
import path from 'node:path';
if(process.env.GITHUB_ACTIONS!=='true')throw new Error('Rendering is restricted to GitHub Actions.');
const mode=process.env.RENDER_MODE||'preview';
await fs.promises.mkdir('output',{recursive:true});
const browser=await ensureBrowser();
const serveUrl=await bundle({entryPoint:path.resolve('src/index.ts'),publicDir:path.resolve('public')});
const composition=await selectComposition({serveUrl,id:'Math9',browserExecutable:browser.path});
if(composition.durationInFrames!==2400||composition.fps!==30)throw new Error('Expected exactly 80 seconds at 30fps.');
const frames=[60,150,210,340,430,540,690,780,910,990,1100,1220,1340,1440,1560,1650,1770,1880,1980,2010,2100,2190,2250,2340,2399];
if(mode==='preview'){
  await fs.promises.mkdir('output/previews',{recursive:true});
  for(const frame of frames){console.log('Preview frame',frame);await renderStill({composition,serveUrl,frame,output:path.resolve(`output/previews/frame-${String(frame).padStart(4,'0')}.png`),browserExecutable:browser.path,imageFormat:'png'});}
  fs.writeFileSync('output/preview-manifest.json',JSON.stringify({sha:process.env.GITHUB_SHA,frames,width:1920,height:1080,fps:30,duration:80,version:2,muted:true},null,2));
}else{
  let last=-1;
  await renderMedia({composition,serveUrl,codec:'h264',muted:true,enforceAudioTrack:false,crf:17,pixelFormat:'yuv420p',outputLocation:path.resolve('output/toan-9-3-loi-sai-v2-80s.mp4'),browserExecutable:browser.path,concurrency:2,onProgress:({progress})=>{const percent=Math.floor(progress*100);if(percent!==last&&percent%10===0){last=percent;console.log(`Render ${percent}%`);}}});
}
