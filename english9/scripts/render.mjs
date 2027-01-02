import {bundle} from '@remotion/bundler';
import {ensureBrowser,selectComposition,renderStill,renderMedia} from '@remotion/renderer';
import fs from 'node:fs';
import path from 'node:path';
if(process.env.GITHUB_ACTIONS!=='true')throw new Error('Preview and render are restricted to GitHub Actions.');
const timeline=JSON.parse(fs.readFileSync('src/timeline.json','utf8'));
const mode=process.env.RENDER_MODE||'preview';
fs.mkdirSync('output',{recursive:true});
const browser=await ensureBrowser();
const serveUrl=await bundle({entryPoint:path.resolve('src/index.ts'),publicDir:path.resolve('public')});
const composition=await selectComposition({serveUrl,id:'English9Verbs',browserExecutable:browser.path});
if(composition.durationInFrames!==7200||composition.fps!==30)throw new Error('Expected exactly 240 seconds.');
const seconds=timeline.segments.flatMap(s=>s.previews);
const frames=seconds.map(s=>Math.round(s*30));
if(mode==='preview'){
 fs.mkdirSync('output/previews',{recursive:true});
 for(const frame of frames){console.log('Preview',frame);await renderStill({composition,serveUrl,frame,output:path.resolve('output/previews/frame-'+String(frame).padStart(4,'0')+'.png'),browserExecutable:browser.path,imageFormat:'png'});}
 for(const [name,start,end] of [['opening',0,179],['red-to-green',Math.round(46.4*30),Math.round(55*30)-1],['meaning-transition',Math.round(121*30),Math.round(125*30)-1]]){
  await renderMedia({composition,serveUrl,codec:'h264',muted:true,enforceAudioTrack:false,crf:20,pixelFormat:'yuv420p',frameRange:[start,end],outputLocation:path.resolve('output/'+name+'.mp4'),browserExecutable:browser.path,concurrency:2});
 }
 fs.writeFileSync('output/preview-manifest.json',JSON.stringify({sha:process.env.GITHUB_SHA,frames,seconds,width:1920,height:1080,fps:30,duration:240,muted:true},null,2));
}else{
 let last=-1;
 await renderMedia({composition,serveUrl,codec:'h264',muted:true,enforceAudioTrack:false,crf:17,pixelFormat:'yuv420p',outputLocation:path.resolve('output/english-9-unit-6-verb-patterns-240s.mp4'),browserExecutable:browser.path,concurrency:2,onProgress:({progress})=>{const percent=Math.floor(progress*100);if(percent!==last&&percent%5===0){last=percent;console.log('Render '+percent+'%')}}});
}
