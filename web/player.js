'use strict';
(function () {
const $=name=>document.getElementById(name);
const video=$('movie'),player=$('cinema'),range=$('progress'),rail=$('chapters'),sheet=$('sheet');
const scenes=window.LY_CHAPTERS,keys=window.LY_KEYS,subtitles=window.LY_SUBTITLES;
const duration=window.LY_LENGTH,firstPoster=video.poster;
const tiles=Array.from(document.querySelectorAll('.scene'));
const pins=Array.from(document.querySelectorAll('.pin'));
const marks=Array.from(document.querySelectorAll('[data-mark]'));
const reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const pad=n=>String(Math.floor(n)).padStart(2,'0');
const clock=n=>pad(n/60)+':'+pad(n%60);
const here=Math.max(0,keys.indexOf(location.hash.slice(1)));
const initial=scenes[here].start<duration?scenes[here].start:0;
let idx=-1, voice=true, subs=false, started=false, waiting=false, failed=false, last=initial;
let hls=null, mode='', queued=initial, buffered=false, reselect=false, pointerActive=false, mediaRetry=0;
let rf, toast, spin, shareIndex=0, playRequest;
function msg(txt){
 clearTimeout(toast);
 $('flash').textContent=txt;
 toast=setTimeout(()=>{$('flash').textContent=''},1700);
}
function icon(name,svg,title){
 $(name).querySelector('use').setAttribute('href','#i-'+svg);
 if(title)$(name).setAttribute('aria-label',title);
}
function current(el,value){
 if(value)el.setAttribute('aria-current','true');
 else el.removeAttribute('aria-current');
}
function arrows(){
 $('earlier').disabled=rail.scrollLeft<=2;
 $('later').disabled=rail.scrollWidth-rail.clientWidth-rail.scrollLeft<3;
}
function slideTo(i,auto=false){
 if(rail.classList.contains('open'))return;
 const dx=tiles[1].offsetLeft-tiles[0].offsetLeft;
 const left=i*dx;
 if(auto && left>=rail.scrollLeft-2 && left+tiles[0].offsetWidth<=rail.scrollLeft+rail.clientWidth+2)return;
 rail.scrollTo({left:Math.max(0,left),behavior:reduce||!started?'instant':'smooth'});
}
function slide(step){
 const size=tiles[1].offsetLeft-tiles[0].offsetLeft;
 const count=Math.round(rail.clientWidth/size);
 slideTo(Math.max(0,Math.round(rail.scrollLeft/size)+step*count));
}
rail.addEventListener('scroll',arrows,{passive:true});
$('earlier').onclick=()=>slide(-1);
$('later').onclick=()=>slide(1);
$('expand').onclick=()=>{
 const on=rail.classList.toggle('open');
 $('expand').setAttribute('aria-expanded',String(on));
 $('expand').querySelector('span').textContent=on?'收起':'全部展开';
 $('earlier').hidden=$('later').hidden=on;
 if(!on)slideTo(idx);
 arrows();
};
window.addEventListener('resize',arrows);
function select(i){
 if(i===idx || !scenes[i])return;
 idx=i;
 const shot=scenes[i];
 $('name').textContent=shot.name;
 $('caption').textContent=shot.explain;
 $('stamp').textContent=shot.time;
 $('counter').textContent=pad(i+1)+' / '+scenes.length;
 pins.forEach(el=>current(el,el.dataset.key===shot.key));
 tiles.forEach((el,k)=>current(el,k===i));
 marks.forEach(el=>el.classList.toggle('hot',el.dataset.mark===shot.key));
 slideTo(i,true);
}
function reflect(time){
 const t=Math.min(duration,Math.max(0,time));
 const i=scenes.filter(s=>s.start<=t+.00001&&s.start<duration).length-1;
 if(i>=0&&i!==idx)select(i);
 if(!pointerActive){
  range.value=t;
  range.style.setProperty('--value',(100*t/duration)+'%');
 }
 if($('now').textContent!==clock(t)){
  $('now').textContent=clock(t);
  range.setAttribute('aria-valuetext',clock(t)+' / '+clock(duration));
 }
 if(subs){
  const r=subtitles.find(u=>u[0]<=t && t<u[1]);
  const words=r?r[2]:'';
  if($('voiceLine').textContent!==words)$('voiceLine').textContent=words;
 }
 last=t;
}
function tick(){
 cancelAnimationFrame(rf);
 if(!video.paused&&!video.ended&&!failed){
  if(queued===null&&!pointerActive)reflect(video.currentTime);
  rf=requestAnimationFrame(tick);
 }
}
function buffer(value){
 waiting=value;
 clearTimeout(spin);
 $('loading').hidden=true;
 if(value&&!failed)spin=setTimeout(()=>{if(waiting&&!failed)$('loading').hidden=false},420);
}
function updatePlay(){
 const end=video.ended;
 if(end)$('start').classList.remove('away');
 $('start').hidden=failed||waiting||(!end&&started);
 $('start').classList.toggle('replay',end);
 icon('start',end?'replay':'play',end?'重新播放':'开始游览');
 icon('togglePlay',video.paused?(end?'replay':'play'):'pause',video.paused?(end?'重新播放':'播放'):'暂停');
}
function fail(note){
 failed=true;buffer(false);
 video.pause();
 $('failnote').textContent=note||'影片载入中断，请重试。';
 $('offline').hidden=false;
 updatePlay();
}
function audioSelection(force=false){
 $('talk').setAttribute('aria-checked',String(voice));
 if(mode==='hls'&&hls){
  const pos=hls.audioTracks.findIndex(t=>t.lang===(voice?'zh':'zxx'));
  if(pos>=0&&hls.audioTrack!==pos)hls.audioTrack=pos;
 }else if(mode==='native'){
  const a=video.audioTracks;
  if(a&&a.length>1){
   let pos=Array.from(a).findIndex(t=>voice?(/^zh(?:o|-|$)/i.test(t.language)||/普通话/.test(t.label)):(t.language==='zxx'||/环境声/.test(t.label)));
   if(pos<0)pos=voice?0:1;
   for(let k=0;k<a.length;k++)a[k].enabled=k===pos;
  }else if(force){
   // Older native players choose the first audio group. Switch the small manifest only.
   const resume=!video.paused;
   queued=last;reselect=true;
   video.src=voice?'tour/master.m3u8':'tour/ambient.m3u8';
   video.load();
   if(resume)start();
  }
 }
}
function source(){
 failed=false;buffered=false;
 $('offline').hidden=true;
 if(hls){hls.destroy();hls=null}
 const native=!!video.canPlayType('application/vnd.apple.mpegurl');
 // Embedded WebKit on Apple devices may omit “Safari” from its user agent.
 const preferNative=native&&('audioTracks' in video||/iP(ad|hone|od)/.test(navigator.userAgent));
 if(window.Hls&&Hls.isSupported()&&!preferNative){
  mode='hls';
  hls=new Hls({autoStartLoad:false,startPosition:queued||0,startLevel:-1,abrEwmaDefaultEstimate:7300000,capLevelToPlayerSize:true,backBufferLength:24,maxBufferLength:17,maxMaxBufferLength:28,enableWorker:true,lowLatencyMode:false});
  hls.on(Hls.Events.MANIFEST_PARSED,()=>{
   audioSelection();
   if(started&&!buffered){buffered=true;hls.startLoad(queued||0)}
  });
  hls.on(Hls.Events.AUDIO_TRACKS_UPDATED,()=>audioSelection());
  hls.on(Hls.Events.ERROR,(evt,d)=>{
   if(!d.fatal)return;
   if(d.type===Hls.ErrorTypes.MEDIA_ERROR&&mediaRetry<1){
    mediaRetry++;hls.recoverMediaError();return;
   }
   fail('影片暂时无法载入，请检查网络后重试。');
  });
  hls.attachMedia(video);
  hls.loadSource('tour/master.m3u8');
 }else if(native){
  mode='native';
  video.src=voice?'tour/master.m3u8':'tour/ambient.m3u8';
  video.load();
 }else{
  mode='unavailable';fail('当前浏览器无法播放此影片，请用 Safari 或 Chrome 打开。');
 }
}
function applyQueue(){
 if(queued===null||video.readyState<1)return;
 const t=queued;
 if(!isFinite(video.duration)||video.duration+.21<t)return;
 queued=null;
 if(Math.abs(video.currentTime-t)>.03)video.currentTime=t;
 reflect(t);
}
function start(){
 if(failed){retry();return;}
 if(video.ended&&queued===null)seek(0);
 started=true;buffer(video.readyState<3);updatePlay();
 if(mode==='hls'&&!buffered){
  if(hls.levels.length){buffered=true;hls.startLoad(queued||0)}
 }
 applyQueue();
 playRequest=video.play();
 if(playRequest)playRequest.catch(e=>{
  if(e.name==='AbortError')return;
  if(e.name==='NotAllowedError'){
   if(!started||video.paused){
    started=false;buffer(false);updatePlay();msg('点击画面开始播放');
   }
  }else if(!failed)fail();
 });
}
function pause(){
 video.pause();buffer(false);updatePlay();
}
function toggle(){if(video.paused)start();else pause()}
function seek(t){
 const pos=Math.max(0,Math.min(t,duration-.001));
 queued=pos;
 reflect(pos);
 if(started)applyQueue();
 else if(!started){video.poster=idx?'images/stops/'+keys[idx]+'.jpg':firstPoster;$('start').classList.toggle('away',idx>0)}
}
function go(i){
 if(scenes[i].start>=duration){msg('该镜头暂未载入');return;}
 if(mode==='unavailable'){
  video.poster=i?'images/stops/'+keys[i]+'.jpg':firstPoster;
  reflect(scenes[i].start);return;
 }
 seek(scenes[i].start);
 start();
 const b=player.getBoundingClientRect();
 if(b.top< -3||b.bottom>window.innerHeight+3)player.scrollIntoView({block:'start',behavior:reduce?'instant':'smooth'});
}
function retry(){
 mediaRetry=0;queued=last;started=false;reselect=false;
 source();if(!failed)start();
}
$('retry').onclick=retry;
[...tiles,...pins].forEach(el=>el.onclick=()=>go(+el.dataset.index));
$('togglePlay').onclick=toggle;
$('picture').onclick=e=>{if(!e.target.closest('#offline'))toggle()};
$('mute').onclick=()=>{video.muted=!video.muted};
video.addEventListener('volumechange',()=>icon('mute',video.muted?'mute':'sound',video.muted?'取消静音':'静音'));
$('talk').onclick=()=>{
 voice=!voice;video.muted=false;audioSelection(true);
 msg(voice?'普通话导览 · 合成语音':'轻音乐与校园环境声');
};
$('sub').onclick=()=>{
 subs=!subs;
 $('sub').setAttribute('aria-pressed',String(subs));
 $('sub').setAttribute('aria-label',(subs?'隐藏':'显示')+'导览字幕');
 $('voiceLine').textContent='';$('voiceLine').hidden=!subs;reflect(last);
 msg(subs?'导览字幕已开启':'导览字幕已关闭');
};
function screenState(){
 const on=!!(document.fullscreenElement||document.webkitFullscreenElement||player.classList.contains('theater'));
 icon('full',on?'small':'full',on?'退出全屏':'全屏');
}
function windowScreen(enabled){
 if(enabled&&(document.fullscreenElement||document.webkitFullscreenElement))return;
 player.classList.toggle('theater',enabled);
 document.body.classList.toggle('theater-mode',enabled);
 document.querySelectorAll('header,.atlas,.rail-top,#chapters,footer').forEach(el=>{el.inert=enabled});
 screenState();
}
function useWindow(){windowScreen(true)}
document.addEventListener('fullscreenerror',useWindow);
document.addEventListener('webkitfullscreenerror',useWindow);
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&player.classList.contains('theater')){
  e.preventDefault();windowScreen(false);document.getElementById('full').focus({preventScroll:true});
 }
});
document.getElementById('full').onclick=async()=>{
 if(player.classList.contains('theater')){windowScreen(false);return}
 try{
  if(document.fullscreenElement)await document.exitFullscreen();
  else if(document.webkitFullscreenElement)document.webkitExitFullscreen();
  else if(player.requestFullscreen&&document.fullscreenEnabled!==false)await player.requestFullscreen();
  else if(player.webkitRequestFullscreen)player.webkitRequestFullscreen();
  else useWindow();
 }catch(_){useWindow()}
};
['fullscreenchange','webkitfullscreenchange'].forEach(name=>document.addEventListener(name,screenState));
range.addEventListener('input',()=>{
 pointerActive=true;
 range.style.setProperty('--value',(100*range.valueAsNumber/duration)+'%');
 reflect(range.valueAsNumber);
});
range.addEventListener('change',()=>{pointerActive=false;seek(range.valueAsNumber)});
range.addEventListener('blur',()=>{pointerActive=false});
range.addEventListener('keydown',e=>{
 if(e.key==='ArrowLeft'||e.key==='ArrowRight'){
  e.preventDefault();pointerActive=false;seek(last+(e.key==='ArrowLeft'?-5:5));
 }
});
document.addEventListener('keydown',e=>{
 if(sheet.open||e.target.closest('button,a,input,label')||e.ctrlKey||e.metaKey||e.altKey)return;
 if(e.code==='Space'){e.preventDefault();toggle()}
 if(e.code==='ArrowRight'||e.code==='ArrowLeft'){e.preventDefault();seek(last+(e.code==='ArrowRight'?5:-5))}
});
window.addEventListener('hashchange',()=>{
 const n=keys.indexOf(location.hash.slice(1));
 if(n>=0&&scenes[n].start<duration)seek(scenes[n].start);
});
video.addEventListener('loadedmetadata',()=>{
 if(started)applyQueue();
 audioSelection();reselect=false;
});
video.addEventListener('canplay',()=>{if(started)applyQueue();buffer(false);updatePlay()});
video.addEventListener('play',()=>{updatePlay();tick()});
video.addEventListener('playing',()=>{buffer(false);updatePlay();tick()});
video.addEventListener('pause',()=>{
 cancelAnimationFrame(rf);if(!reselect){buffer(false)}updatePlay();
});
video.addEventListener('ended',()=>{buffer(false);updatePlay();reflect(duration);cancelAnimationFrame(rf)});
video.addEventListener('seeked',()=>{updatePlay();if(queued===null&&!pointerActive)reflect(video.currentTime)});
video.addEventListener('waiting',()=>{if(!video.paused&&started)buffer(true)});
video.addEventListener('timeupdate',()=>{
 if(!pointerActive&&queued===null&&started&&!video.seeking)reflect(video.currentTime);
});
video.addEventListener('error',()=>{if(mode==='native'&&!reselect)fail()});
$('creditLink').onclick=()=>{
 const el=$('credits'),on=el.hidden;
 el.hidden=!on;
 $('creditLink').setAttribute('aria-expanded',String(on));
 $('creditLink').querySelector('span').textContent=on?'收起说明':'关于作品';
 if(on)document.querySelector('footer').scrollIntoView({behavior:reduce?'instant':'smooth',block:'start'});
};
document.querySelectorAll('#credits a').forEach(a=>{a.target='_blank';a.rel='noopener noreferrer'});
const local=location.hostname==='127.0.0.1'||location.hostname==='localhost';
function updateShare(){
 const point=$('fromHere').checked&&shareIndex>0;
 const code=point?keys[shareIndex]:'';
 const main=location.origin+location.pathname.replace(/index\.html$/,'');
 $('shareLink').value=main+(code?'#'+code:'');
 const same=!local&&typeof window.qrcode==='function';
 $('qr').hidden=!same;
 if(same){
  const q=window.qrcode(0,'M');
  q.addData($('shareLink').value,'Byte');q.make();
  const count=q.getModuleCount(),canvas=document.createElement('canvas');
  const size=10,pad=4;
  canvas.width=canvas.height=(count+pad*2)*size;
  const g=canvas.getContext('2d');
  g.fillStyle='#fff';g.fillRect(0,0,canvas.width,canvas.height);g.fillStyle='#183c34';
  for(let i=0;i<count;i++)for(let j=0;j<count;j++)if(q.isDark(i,j))g.fillRect((j+pad)*size,(i+pad)*size,size,size);
  $('qr').src=canvas.toDataURL('image/png');
  $('qr').alt=point?'扫码从'+scenes[shareIndex].name+'开始播放':'扫码打开荔园晴日';
 }
 $('shareIntro').textContent=(same?'扫码':'')+(point?'从「'+scenes[shareIndex].name+'」开始游览':'看完整的校园漫游');
 $('copied').textContent=local?'本机预览链接仅供此设备使用':'';
}
$('share').onclick=()=>{
 if(!video.paused)pause();
 shareIndex=Math.max(0,idx);
 $('partial').hidden=shareIndex===0;
 $('fromHere').checked=shareIndex>0;
 updateShare();
 if(sheet.showModal)sheet.showModal();else sheet.setAttribute('open','');
};
$('fromHere').onchange=updateShare;
$('dismiss').onclick=()=>sheet.close();
sheet.addEventListener('click',ev=>{
 const b=sheet.getBoundingClientRect();
 if(ev.target===sheet&&(ev.clientX<b.left||ev.clientX>b.right||ev.clientY<b.top||ev.clientY>b.bottom))sheet.close();
});
$('shareLink').onclick=()=>$('shareLink').select();
$('copy').onclick=async()=>{
 let ok=false;
 try{await navigator.clipboard.writeText($('shareLink').value);ok=true}
 catch(err){
  $('shareLink').focus();$('shareLink').select();
  try{ok=document.execCommand('copy')}catch(_){}
 }
 $('copied').textContent=ok?'链接已复制':'请长按或选中上方链接复制';
};
video.controls=false;range.max=duration;$('total').textContent=clock(duration);
$('controls').hidden=false;$('start').hidden=false;
seek(initial);source();updatePlay();arrows();
})();
