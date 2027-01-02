import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Audio, Composition, Sequence, cancelRender, continueRender, delayRender, staticFile} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {Intro, Outro} from './scenes/Bookends';
import {AbsoluteValue} from './scenes/AbsoluteValue';
import {Inequalities} from './scenes/Inequalities';
import {Discriminant} from './scenes/Discriminant';
import {Background, Footer, SceneGate} from './design';
import './style.css';
const MathVideo: React.FC = () => {
  const [handle] = useState(() => delayRender('Loading bundled Vietnamese typefaces'));
  useEffect(() => {let alive = true; (async () => {
    await loadFont({family:'Alfa Slab One',url:staticFile('fonts/AlfaSlabOne-Regular.ttf'),weight:'400'});
    await loadFont({family:'Momo Trust Display',url:staticFile('fonts/MomoTrustDisplay-Regular.ttf'),weight:'400'});
    for (const weight of ['400','500','600','700']) await loadFont({family:'Prompt',url:staticFile(`fonts/Prompt-${weight}.ttf`),weight});
    await document.fonts.ready;
    if (alive) continueRender(handle);
  })().catch(cancelRender); return () => {alive=false;}; },[handle]);
  return <AbsoluteFill style={{fontFamily:'Prompt',color:'#3D241D',overflow:'hidden'}}>
    <Background/>
    <Sequence from={0} durationInFrames={180} name="Opening"><SceneGate duration={180}><Intro/></SceneGate></Sequence>
    <Sequence from={180} durationInFrames={570} name="01 Absolute value"><SceneGate duration={570}><AbsoluteValue/></SceneGate></Sequence>
    <Sequence from={750} durationInFrames={660} name="02 Inequalities"><SceneGate duration={660}><Inequalities/></SceneGate></Sequence>
    <Sequence from={1410} durationInFrames={660} name="03 Discriminants"><SceneGate duration={660}><Discriminant/></SceneGate></Sequence>
    <Sequence from={2070} durationInFrames={180} name="Three things to remember"><SceneGate duration={180} last><Outro/></SceneGate></Sequence>
    <Footer/>
    {[0,180,465,750,1050,1410,1740,2070].map((start,i)=><Sequence key={start} from={start} name={`Narration ${i+1}`}><Audio src={staticFile(`audio/${i}.mp3`)} volume={0.95}/></Sequence>)}
  </AbsoluteFill>;
};
export const Root: React.FC = () => <Composition id="Math9" component={MathVideo} width={1920} height={1080} fps={30} durationInFrames={2250}/>;
