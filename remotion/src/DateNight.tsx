import React from 'react';
import {
  AbsoluteFill, Audio, Img, OffthreadVideo, interpolate, spring, staticFile,
  useCurrentFrame, useVideoConfig, Easing,
} from 'remotion';

const fontCss = `
@font-face{font-family:Inter;src:url(${staticFile('inter-latin-400-normal.woff2')});font-weight:400}
@font-face{font-family:Inter;src:url(${staticFile('inter-latin-600-normal.woff2')});font-weight:600}
@font-face{font-family:Corm;src:url(${staticFile('cormorant-garamond-latin-600-normal.woff2')});font-weight:600}
@font-face{font-family:Corm;src:url(${staticFile('cormorant-garamond-latin-500-italic.woff2')});font-weight:500;font-style:italic}
@font-face{font-family:Jost;src:url(${staticFile('jost-latin-400-normal.woff2')});font-weight:400}
@font-face{font-family:Jost;src:url(${staticFile('jost-latin-500-normal.woff2')});font-weight:500}
@font-face{font-family:Syne;src:url(${staticFile('syne-latin-800-normal.woff2')});font-weight:800}
`;

const Heart: React.FC<{size?: number; color?: string}> = ({size = 34, color = '#E0627A'}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" style={{display: 'inline-block', verticalAlign: '-0.12em'}}>
    <path fill={color} d="M12 21s-7.5-4.6-9.6-9.3C.9 8.3 3 4.5 6.7 4.5c2.1 0 3.6 1.2 4.3 2.5.7-1.3 2.2-2.5 4.3-2.5 3.7 0 5.8 3.8 4.3 7.2C19.5 16.4 12 21 12 21z" />
  </svg>
);

type Msg =
  | {kind: 'text'; from: 'me' | 'her'; at: number; text: React.ReactNode; h: number}
  | {kind: 'link'; from: 'me'; at: number; img: string; domain: string; title: string; h: number};

type Lang = 'en' | 'id';
const T = {
  en: {
    contact: 'her', hookA: 'She said: ', hookB: '“you pick the restaurant.”',
    m: ['you pick the restaurant tonight :)', 'say less', '', 'babe… the menu is a PDF', 'a 14 MB PDF', "and the photo says 'image not found'",
      "ok that one's on me", 'the place from your instagram?', "they don't even have a website", 'just a WhatsApp number that never replies',
      'ok. last one. trust me', '', 'wait.', 'the menu is actually readable??', 'and I can book a table right here', 'booked. 8pm'],
    r1: 'A good website closes the deal', r2: 'before you say a word.', r3: 'RESERVATIONS IN FOUR STEPS · BUILT FOR THE PHONE',
    e1: 'CONCEPT RESTAURANT WEBSITE', e2: 'Your restaurant could be next.', e3: 'Link in bio.',
  },
  id: {
    contact: 'ayang', hookA: 'Dia bilang: ', hookB: '“terserah kamu mau makan di mana.”',
    m: ['terserah kamu deh mau makan di mana :)', 'siap, serahin ke aku', '', 'yang… menunya PDF', '14 MB pula', "terus fotonya 'image not found'",
      'oke yang itu salahku', 'yang dari IG kamu itu?', 'mereka bahkan ga punya website', 'cuma nomor WA yang ga pernah bales',
      'oke. terakhir. percaya deh', '', 'bentar.', 'menunya kebaca jelas??', 'terus bisa langsung booking meja di sini', 'udah aku booking. jam 8'],
    r1: 'Website yang bagus bikin deal', r2: 'sebelum kamu ngomong apa-apa.', r3: 'RESERVASI 4 LANGKAH · NYAMAN DIBUKA DI HP',
    e1: 'KONSEP WEBSITE RESTORAN', e2: 'Punya restoran? Website kayak gini bisa.', e3: 'DM aja.',
  },
};
const TIMES = [10, 80, 125, 250, 305, 360, 425, 480, 570, 625, 690, 745, 870, 920, 980, 1040];
const FROM: ('me' | 'her')[] = ['her', 'me', 'me', 'her', 'her', 'her', 'me', 'me', 'her', 'her', 'me', 'me', 'her', 'her', 'her', 'her'];
const textH = (s: string) => 64 + 54 * Math.ceil((s.length * 21.5) / 650);
const getMsgs = (lang: Lang): Msg[] => TIMES.map((at, i) => {
  if (i === 2) return {kind: 'link', from: 'me', at, img: 'old-site.jpg', domain: 'dinos-trattoria-1998.com', title: "Dino's Trattoria · WELCOME!!!", h: 470};
  if (i === 11) return {kind: 'link', from: 'me', at, img: 'ryvelle-poster.jpg', domain: 'ryvelle.pages.dev', title: 'Ryvelle · Reserve a table', h: 470};
  const str = T[lang].m[i];
  const text = i === 15 ? <>{str} <Heart /></> : str;
  return {kind: 'text', from: FROM[i], at, text, h: textH(str + (i === 15 ? '  ' : ''))};
});
const TYPING = [
  {start: 215, end: 250},
  {start: 535, end: 570},
  {start: 830, end: 870},
];

const VIEW_H = 1180;

const Bubble: React.FC<{m: Msg; p: number}> = ({m, p}) => {
  const me = m.from === 'me';
  const base: React.CSSProperties = {
    alignSelf: me ? 'flex-end' : 'flex-start',
    transform: `translateY(${(1 - p) * 40}px) scale(${0.85 + 0.15 * p})`,
    transformOrigin: me ? 'bottom right' : 'bottom left',
    opacity: p,
    marginBottom: 20,
  };
  if (m.kind === 'link') {
    return (
      <div style={{...base, width: 640, borderRadius: 34, overflow: 'hidden', background: '#2E5E4E', boxShadow: '0 10px 30px rgba(0,0,0,.35)'}}>
        <Img src={staticFile(m.img)} style={{width: 640, height: 340, objectFit: 'cover', display: 'block'}} />
        <div style={{padding: '18px 26px 22px'}}>
          <div style={{fontFamily: 'Inter', fontWeight: 600, fontSize: 32, color: '#fff'}}>{m.title}</div>
          <div style={{fontFamily: 'Inter', fontSize: 26, color: 'rgba(255,255,255,.7)', marginTop: 4}}>{m.domain}</div>
        </div>
      </div>
    );
  }
  return (
    <div style={{
      ...base, maxWidth: 720, padding: '22px 32px', borderRadius: 40,
      borderBottomRightRadius: me ? 12 : 40, borderBottomLeftRadius: me ? 40 : 12,
      background: me ? '#2E5E4E' : '#2B2623', color: me ? '#fff' : '#F1ECE4',
      fontFamily: 'Inter', fontSize: 42, lineHeight: 1.25,
    }}>{m.text}</div>
  );
};

const Typing: React.FC<{frame: number; p: number}> = ({frame, p}) => (
  <div style={{alignSelf: 'flex-start', opacity: p, transform: `scale(${0.8 + 0.2 * p})`, transformOrigin: 'bottom left',
    background: '#2B2623', borderRadius: 40, borderBottomLeftRadius: 12, padding: '28px 34px', display: 'flex', gap: 12, marginBottom: 20}}>
    {[0, 1, 2].map((i) => (
      <div key={i} style={{width: 18, height: 18, borderRadius: 9, background: '#A39A90',
        transform: `translateY(${Math.sin((frame - i * 4) / 3.2) * -6}px)`}} />
    ))}
  </div>
);

const Chat: React.FC<{lang: Lang}> = ({lang}) => {
  const MSGS = getMsgs(lang);
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const prog = (at: number) => spring({frame: frame - at, fps, config: {damping: 16, stiffness: 160}});
  let content = 0;
  MSGS.forEach((m) => (content += m.h * Math.min(1, prog(m.at))));
  const typingP = TYPING.map((t) =>
    interpolate(frame, [t.start, t.start + 6, t.end - 2, t.end], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}),
  );
  typingP.forEach((p) => (content += 104 * p));
  const offset = Math.max(0, content - VIEW_H + 90);

  return (
    <div style={{position: 'absolute', left: 50, top: 470, width: 980, height: 1290, borderRadius: 56, background: '#1B1715',
      boxShadow: '0 30px 80px rgba(0,0,0,.55)', overflow: 'hidden', border: '2px solid #2C2622'}}>
      <div style={{height: 110, display: 'flex', alignItems: 'center', gap: 22, padding: '0 36px', borderBottom: '2px solid #2C2622', background: '#1F1A18'}}>
        <div style={{width: 64, height: 64, borderRadius: 32, background: 'linear-gradient(135deg,#E0627A,#B49A72)'}} />
        <div style={{fontFamily: 'Inter', fontWeight: 600, fontSize: 38, color: '#F1ECE4'}}>{T[lang].contact} <Heart size={30} /></div>
      </div>
      <div style={{position: 'absolute', top: 110, bottom: 0, left: 0, right: 0, overflow: 'hidden'}}>
        <div style={{position: 'absolute', left: 36, right: 36, top: 30, display: 'flex', flexDirection: 'column', transform: `translateY(${-offset}px)`}}>
          {MSGS.map((m, i) => {
            const p = prog(m.at);
            if (frame < m.at) return null;
            const typingBefore = TYPING.findIndex((t) => t.end === m.at);
            return (
              <React.Fragment key={i}>
                <Bubble m={m} p={Math.min(1, p)} />
              </React.Fragment>
            );
          })}
          {TYPING.map((t, i) => (frame >= t.start && frame < t.end ? <Typing key={i} frame={frame} p={typingP[i]} /> : null))}
        </div>
      </div>
    </div>
  );
};

const Hook: React.FC<{lang: Lang}> = ({lang}) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [0, 10], [0, 1], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  return (
    <div style={{position: 'absolute', top: 170, left: 70, right: 70, opacity: p, transform: `translateY(${(1 - p) * 30}px)`}}>
      <div style={{display: 'inline-block', fontFamily: 'Inter', fontWeight: 600, fontSize: 26, letterSpacing: 3, color: '#B49A72',
        border: '2px solid #B49A72', borderRadius: 30, padding: '6px 18px', marginBottom: 22}}>SKIT</div>
      <div style={{fontFamily: 'Inter', fontWeight: 600, fontSize: 70, lineHeight: 1.12, color: '#fff'}}>
        {T[lang].hookA}<span style={{color: '#E9C98F'}}>{T[lang].hookB}</span>
      </div>
    </div>
  );
};

const Reveal: React.FC<{lang: Lang}> = ({lang}) => {
  const frame = useCurrentFrame(); // local, starts at 0
  const fade = interpolate(frame, [0, 14], [0, 1], {extrapolateRight: 'clamp'});
  const l1 = interpolate(frame, [10, 26], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const l2 = interpolate(frame, [24, 40], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const zoom = interpolate(frame, [0, 200], [1.06, 1.0]);
  return (
    <AbsoluteFill style={{background: '#F4EFE6', opacity: fade}}>
      <div style={{position: 'absolute', top: 250, left: 80, right: 80, textAlign: 'center', color: '#1F3A2E'}}>
        <div style={{fontFamily: 'Corm', fontWeight: 600, fontSize: lang === 'id' ? 88 : 96, lineHeight: 1.02, opacity: l1, transform: `translateY(${(1 - l1) * 30}px)`}}>
          {T[lang].r1}
        </div>
        <div style={{fontFamily: 'Corm', fontStyle: 'italic', fontWeight: 500, fontSize: lang === 'id' ? 76 : 92, color: '#A9874F', marginTop: 12, opacity: l2, transform: `translateY(${(1 - l2) * 30}px)`}}>
          {T[lang].r2}
        </div>
      </div>
      <div style={{position: 'absolute', top: 760, left: 60, width: 960, borderRadius: 28, overflow: 'hidden', background: '#111',
        boxShadow: '0 40px 90px rgba(31,58,46,.35)', transform: `scale(${zoom})`}}>
        <div style={{height: 44, background: '#E9E3D8', display: 'flex', alignItems: 'center', gap: 12, padding: '0 20px'}}>
          {['#E0A49A', '#E7CF97', '#A9C3A3'].map((c) => <div key={c} style={{width: 16, height: 16, borderRadius: 8, background: c}} />)}
          <div style={{marginLeft: 20, fontFamily: 'Jost', fontSize: 22, color: '#6B6258'}}>ryvelle.pages.dev</div>
        </div>
        <OffthreadVideo src={staticFile('ryvelle-preview.mp4')} muted style={{width: 960, height: 600, display: 'block'}} />
      </div>
      <div style={{position: 'absolute', top: 1500, width: '100%', textAlign: 'center', fontFamily: 'Jost', fontSize: 30, letterSpacing: 4, color: '#6B6258'}}>
        {T[lang].r3}
      </div>
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{lang: Lang}> = ({lang}) => {
  const frame = useCurrentFrame();
  const a = interpolate(frame, [0, 14], [0, 1], {extrapolateRight: 'clamp'});
  const b = interpolate(frame, [14, 30], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: '#1F3A2E', opacity: a, alignItems: 'center', justifyContent: 'center', textAlign: 'center'}}>
      <div style={{fontFamily: 'Corm', fontWeight: 600, fontSize: 170, color: '#F4EFE6', lineHeight: 1}}>Ryvelle</div>
      <div style={{fontFamily: 'Jost', fontSize: 32, letterSpacing: 5, color: '#C9A96E', marginTop: 20}}>{T[lang].e1}</div>
      <div style={{opacity: b, marginTop: 120, fontFamily: 'Jost', fontWeight: 500, fontSize: 52, color: '#F4EFE6', lineHeight: 1.3}}>
        {T[lang].e2}<br />
        <span style={{color: '#C9A96E'}}>{T[lang].e3}</span>
      </div>
      <div style={{opacity: b, position: 'absolute', bottom: 220, fontFamily: 'Syne', fontWeight: 800, fontSize: 44, letterSpacing: 8, color: '#F4EFE6'}}>MATRYX</div>
    </AbsoluteFill>
  );
};

export const DateNight: React.FC<{lang: Lang}> = ({lang}) => {
  const frame = useCurrentFrame();
  const out = interpolate(frame, [1120, 1142], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const push = interpolate(frame, [1120, 1142], [1, 1.25], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.in(Easing.cubic)});
  return (
    <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 30%, #2A221E 0%, #120F0E 70%)'}}>
      <style>{fontCss}</style>
      <Audio src={staticFile('sound.wav')} />
      {frame < 1142 && (
        <AbsoluteFill style={{opacity: out, transform: `scale(${push})`}}>
          <Hook lang={lang} />
          <Chat lang={lang} />
        </AbsoluteFill>
      )}
      {frame >= 1130 && frame < 1330 && (
        <AbsoluteFill>
          <SeqWrap from={1130}><Reveal lang={lang} /></SeqWrap>
        </AbsoluteFill>
      )}
      {frame >= 1315 && <SeqWrap from={1315}><EndCard lang={lang} /></SeqWrap>}
    </AbsoluteFill>
  );
};

import {Sequence} from 'remotion';
const SeqWrap: React.FC<{from: number; children: React.ReactNode}> = ({from, children}) => (
  <Sequence from={from} layout="none">{children}</Sequence>
);
