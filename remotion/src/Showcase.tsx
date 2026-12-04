import React from 'react';
import {
  AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, spring, staticFile,
  useCurrentFrame, useVideoConfig, Easing,
} from 'remotion';

export type Seg =
  | {kind: 'hook'; dur: number; photo: string; kicker: string; text: string}
  | {kind: 'clip'; dur: number; device: 'phone' | 'desktop'; src: string; start: number; rate: number; label: string; sub: string}
  | {kind: 'trio'; dur: number; d: string; t: string; m: string; label: string; sub: string}
  | {kind: 'end'; dur: number; name: string; line: string; cta: string};

export type ShowcaseProps = {segs: Seg[]; audio: string; accent: string; bg: string; ink: string};

const css = `
@font-face{font-family:Syne;src:url(${staticFile('syne-latin-800-normal.woff2')});font-weight:800}
@font-face{font-family:Man;src:url(${staticFile('manrope-latin-400-normal.woff2')});font-weight:400}
@font-face{font-family:Man;src:url(${staticFile('manrope-latin-600-normal.woff2')});font-weight:600}
@font-face{font-family:Man;src:url(${staticFile('manrope-latin-700-normal.woff2')});font-weight:700}
`;

const useIn = (delay = 0, damping = 15) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  return spring({frame: f - delay, fps, config: {damping, stiffness: 140}});
};
const outFade = (dur: number) => {
  const f = useCurrentFrame();
  return interpolate(f, [dur - 8, dur], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
};

const Label: React.FC<{label: string; sub: string; p: ShowcaseProps; top?: number}> = ({label, sub, p, top = 230}) => {
  const a = useIn(2); const b = useIn(8);
  return (
    <div style={{position: 'absolute', top, left: 80, right: 80}}>
      <div style={{fontFamily: 'Syne', fontWeight: 800, fontSize: 78, lineHeight: 1.02, color: p.ink,
        opacity: a, transform: `translateY(${(1 - a) * 40}px)`}}>{label}</div>
      <div style={{fontFamily: 'Man', fontSize: 38, lineHeight: 1.35, color: p.ink, opacity: 0.72 * b, marginTop: 22,
        transform: `translateY(${(1 - b) * 30}px)`}}>{sub}</div>
    </div>
  );
};

const Hook: React.FC<{s: Extract<Seg, {kind: 'hook'}>; p: ShowcaseProps}> = ({s, p}) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, s.dur], [1.12, 1.0]);
  const words = s.text.split(' ');
  const maxLen = Math.max(...words.map((w) => w.length));
  const fs = Math.min(84, Math.floor(900 / (maxLen * 0.98)));
  return (
    <AbsoluteFill style={{opacity: outFade(s.dur)}}>
      <Img src={staticFile(s.photo)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: 'center 62%', transform: `scale(${z})`}} />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(10,14,12,.55) 0%, rgba(10,14,12,.35) 35%, rgba(10,14,12,.93) 72%, rgba(10,14,12,.96) 100%)'}} />
      <div style={{position: 'absolute', left: 80, right: 80, bottom: 360}}>
        <div style={{fontFamily: 'Man', fontWeight: 700, fontSize: 30, letterSpacing: 4, color: p.accent, marginBottom: 26}}>{s.kicker.toUpperCase()}</div>
        <div style={{fontFamily: 'Syne', fontWeight: 800, fontSize: fs, lineHeight: 1.04, color: '#fff'}}>
          {words.map((w, i) => {
            const a = spring({frame: f - 4 - i * 3, fps: 30, config: {damping: 14, stiffness: 170}});
            return <span key={i} style={{display: 'inline-block', marginRight: 22, opacity: a, transform: `translateY(${(1 - a) * 50}px)`}}>{w}</span>;
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Phone: React.FC<{children: React.ReactNode; w: number}> = ({children, w}) => {
  const pad = Math.round(w * 0.04); const h = Math.round((w - 2 * pad) * 844 / 390) + 2 * pad;
  return (
    <div style={{width: w, height: h, background: '#151816', borderRadius: w * 0.15, padding: pad, boxShadow: '0 50px 90px rgba(0,0,0,.35)'}}>
      <div style={{width: '100%', height: '100%', borderRadius: w * 0.115, overflow: 'hidden', position: 'relative'}}>{children}</div>
    </div>
  );
};
const Browser: React.FC<{children: React.ReactNode; w: number}> = ({children, w}) => (
  <div style={{width: w, borderRadius: 26, overflow: 'hidden', background: '#DCD8CC', boxShadow: '0 50px 90px rgba(0,0,0,.30)'}}>
    <div style={{height: 46, display: 'flex', alignItems: 'center', gap: 12, padding: '0 22px'}}>
      {['#D9A39A', '#E5CC95', '#A9C1A1'].map((c) => <div key={c} style={{width: 15, height: 15, borderRadius: 8, background: c}} />)}
    </div>
    <div style={{width: w, height: Math.round(w * 900 / 1440), position: 'relative', overflow: 'hidden'}}>{children}</div>
  </div>
);

const Clip: React.FC<{s: Extract<Seg, {kind: 'clip'}>; p: ShowcaseProps}> = ({s, p}) => {
  const f = useCurrentFrame();
  const a = useIn(0, 18);
  const z = interpolate(f, [0, s.dur], [1.0, 1.04]);
  const vid = <OffthreadVideo src={staticFile(s.src)} muted startFrom={Math.round(s.start * 30)} playbackRate={s.rate}
    style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: 'top'}} />;
  return (
    <AbsoluteFill style={{background: p.bg, opacity: outFade(s.dur)}}>
      <Label label={s.label} sub={s.sub} p={p} />
      <div style={{position: 'absolute', left: 0, right: 0, top: s.device === 'phone' ? 640 : 820, display: 'flex', justifyContent: 'center',
        transform: `translateY(${(1 - a) * 260}px) scale(${z})`, opacity: a}}>
        {s.device === 'phone' ? <Phone w={500}>{vid}</Phone> : <Browser w={960}>{vid}</Browser>}
      </div>
    </AbsoluteFill>
  );
};

const Trio: React.FC<{s: Extract<Seg, {kind: 'trio'}>; p: ShowcaseProps}> = ({s, p}) => {
  const a = useIn(4); const b = useIn(12); const c = useIn(20);
  const img = (src: string) => <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: 'top'}} />;
  return (
    <AbsoluteFill style={{background: p.bg, opacity: outFade(s.dur)}}>
      <Label label={s.label} sub={s.sub} p={p} />
      <div style={{position: 'absolute', left: 60, top: 760, opacity: a, transform: `translateX(${(1 - a) * -200}px)`}}><Browser w={860}>{img(s.d)}</Browser></div>
      <div style={{position: 'absolute', left: 420, top: 1080, opacity: b, transform: `translateY(${(1 - b) * 200}px)`}}>
        <div style={{width: 420, height: 590, background: '#151816', borderRadius: 40, padding: 16, boxShadow: '0 40px 80px rgba(0,0,0,.3)'}}>
          <div style={{width: '100%', height: '100%', borderRadius: 26, overflow: 'hidden'}}>{img(s.t)}</div>
        </div>
      </div>
      <div style={{position: 'absolute', left: 760, top: 1180, opacity: c, transform: `translateY(${(1 - c) * 200}px)`}}><Phone w={250}>{img(s.m)}</Phone></div>
    </AbsoluteFill>
  );
};

const End: React.FC<{s: Extract<Seg, {kind: 'end'}>; p: ShowcaseProps}> = ({s, p}) => {
  const a = useIn(0); const b = useIn(10); const c = useIn(18);
  return (
    <AbsoluteFill style={{background: '#252B27', alignItems: 'flex-start', justifyContent: 'center', padding: '0 80px'}}>
      <div style={{fontFamily: 'Syne', fontWeight: 800, fontSize: 140, color: '#E8E6DE', opacity: a, transform: `translateY(${(1 - a) * 40}px)`}}>{s.name}</div>
      <div style={{fontFamily: 'Man', fontSize: 40, color: '#CFCBBE', marginTop: 18, opacity: b, lineHeight: 1.35}}>{s.line}</div>
      <div style={{width: 130, height: 5, background: p.accent, margin: '70px 0 50px', opacity: c}} />
      <div style={{fontFamily: 'Man', fontWeight: 700, fontSize: 50, color: p.accent, opacity: c, lineHeight: 1.3, whiteSpace: 'pre-line'}}>{s.cta}</div>
      <div style={{position: 'absolute', bottom: 260, left: 80, fontFamily: 'Syne', fontWeight: 800, fontSize: 40, letterSpacing: 8, color: '#E8E6DE', opacity: c}}>MATRYX</div>
    </AbsoluteFill>
  );
};

export const Showcase: React.FC<ShowcaseProps> = (p) => {
  let t = 0;
  return (
    <AbsoluteFill style={{background: p.bg}}>
      <style>{css}</style>
      <Audio src={staticFile(p.audio)} />
      {p.segs.map((s, i) => {
        const from = t; t += s.dur;
        return (
          <Sequence key={i} from={from} durationInFrames={s.dur} layout="none">
            {s.kind === 'hook' ? <Hook s={s} p={p} /> : s.kind === 'clip' ? <Clip s={s} p={p} /> : s.kind === 'trio' ? <Trio s={s} p={p} /> : <End s={s} p={p} />}
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
