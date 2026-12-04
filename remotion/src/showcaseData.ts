import type {ShowcaseProps} from './Showcase';
const RY_BG = '#E8E6DE';
const clip = (device: 'phone'|'desktop', src: string, start: number, rate: number, label: string, sub: string) =>
  ({kind: 'clip' as const, dur: 180, device, src, start, rate, label, sub});

export const ryasa = (lang: 'en'|'id'): ShowcaseProps => ({
  bg: RY_BG, ink: '#252B27', accent: '#B49A72', audio: 'sc/ryasa-sound.wav',
  segs: lang === 'en' ? [
    {kind: 'hook', dur: 90, photo: 'sc/ryasa/photo.jpg', kicker: 'Villa website · Ubud', text: 'POV: your villa website finally matches the view'},
    clip('phone', 'sc/ryasa/v-m-hero.mp4', 0.3, 1.0, 'Sells the feeling first', 'Jungle view, one calm line, then the booking form slides up.'),
    clip('desktop', 'sc/ryasa/v-d-villas.mp4', 0.4, 1.8, 'Villas that glide', 'Scroll down and the cards move sideways. Tap one, open its page.'),
    clip('desktop', 'sc/ryasa/v-d-day.mp4', 1.5, 3.0, 'A day told by the clock', 'From 6:00 mist to 19:00 lights low, one photo per hour.'),
    clip('phone', 'sc/ryasa/v-m-modes.mp4', 0.5, 1.15, 'Dark mode + 2 languages', 'One tap each. Remembered on every page.'),
    {kind: 'trio', dur: 150, d: 'sc/ryasa/d-hero.png', t: 'sc/ryasa/t-inside.png', m: 'sc/ryasa/m-hero.png', label: 'Desktop. Tablet. Phone.', sub: 'Built for every screen your guests use.'},
    {kind: 'end', dur: 150, name: 'Ryasa', line: 'Concept villa website by MATRYX', cta: 'Own a villa?\nLink in bio.'},
  ] : [
    {kind: 'hook', dur: 90, photo: 'sc/ryasa/photo.jpg', kicker: 'Website villa · Ubud', text: 'POV: website villamu akhirnya secantik pemandangannya'},
    clip('phone', 'sc/ryasa/v-m-hero.mp4', 0.3, 1.0, 'Jual suasananya dulu', 'Pemandangan hutan, satu kalimat tenang, lalu form booking muncul.'),
    clip('desktop', 'sc/ryasa/v-d-villas.mp4', 0.4, 1.8, 'Villa yang meluncur', 'Scroll ke bawah, kartunya geser ke samping. Klik, buka halamannya.'),
    clip('desktop', 'sc/ryasa/v-d-day.mp4', 1.5, 3.0, 'Sehari di villa, ikut jam', 'Dari kabut jam 6 pagi sampai lampu redup jam 7 malam.'),
    clip('phone', 'sc/ryasa/v-m-modes.mp4', 0.5, 1.15, 'Dark mode + 2 bahasa', 'Sekali tap. Diingat di semua halaman.'),
    {kind: 'trio', dur: 150, d: 'sc/ryasa/d-hero.png', t: 'sc/ryasa/t-inside.png', m: 'sc/ryasa/m-hero.png', label: 'Laptop. Tablet. HP.', sub: 'Rapi di semua layar tamumu.'},
    {kind: 'end', dur: 150, name: 'Ryasa', line: 'Konsep website villa oleh MATRYX', cta: 'Punya villa?\nDM aja.'},
  ],
});

export const ryeo = (lang: 'en'|'id'): ShowcaseProps => ({
  bg: '#EFE6D6', ink: '#1E1F1C', accent: '#6F7F3C', audio: 'sc/ryeo-sound.wav',
  segs: lang === 'en' ? [
    {kind: 'hook', dur: 90, photo: 'sc/ryeo/photo.png', kicker: 'Product landing page', text: "This landing page made me want a watch I don't need"},
    clip('desktop', 'sc/ryeo/v-d-hero.mp4', 1.5, 1.9, 'Stops the scroll', 'A giant watch, a live clock, and the camera moves in.'),
    clip('phone', 'sc/ryeo/v-m-hero.mp4', 1.2, 1.25, 'Just as smooth on a phone', 'Every animation rebuilt for small screens.'),
    clip('desktop', 'sc/ryeo/v-d-inside.mp4', 1.5, 2.3, 'Five layers, nothing extra', 'Keep scrolling and the watch comes apart.'),
    clip('desktop', 'sc/ryeo/v-d-straps.mp4', 1.4, 0.95, 'Pick a strap', 'The watch face changes with it.'),
    {kind: 'trio', dur: 150, d: 'sc/ryeo/d-lens.png', t: 'sc/ryeo/t-hero.png', m: 'sc/ryeo/m-hero.png', label: 'Desktop. Tablet. Phone.', sub: 'One landing page, every screen.'},
    {kind: 'end', dur: 150, name: 'Ryeo', line: 'Concept landing page by MATRYX', cta: 'Launching a product?\nLink in bio.'},
  ] : [
    {kind: 'hook', dur: 90, photo: 'sc/ryeo/photo.png', kicker: 'Landing page produk', text: 'Landing page ini bikin pengen beli jam yang gak dibutuhin'},
    clip('desktop', 'sc/ryeo/v-d-hero.mp4', 1.5, 1.9, 'Bikin berhenti scroll', 'Jam raksasa, jam yang jalan beneran, lalu kamera mendekat.'),
    clip('phone', 'sc/ryeo/v-m-hero.mp4', 1.2, 1.25, 'Di HP tetap mulus', 'Semua animasi dibuat ulang untuk layar kecil.'),
    clip('desktop', 'sc/ryeo/v-d-inside.mp4', 1.5, 2.3, '5 lapisan, tanpa basa-basi', 'Scroll terus, jamnya terurai satu per satu.'),
    clip('desktop', 'sc/ryeo/v-d-straps.mp4', 1.4, 0.95, 'Ganti strap', 'Tampilan layarnya ikut berubah.'),
    {kind: 'trio', dur: 150, d: 'sc/ryeo/d-lens.png', t: 'sc/ryeo/t-hero.png', m: 'sc/ryeo/m-hero.png', label: 'Laptop. Tablet. HP.', sub: 'Satu landing page, semua layar.'},
    {kind: 'end', dur: 150, name: 'Ryeo', line: 'Konsep landing page oleh MATRYX', cta: 'Mau launching produk?\nDM aja.'},
  ],
});
export const total = (p: ShowcaseProps) => p.segs.reduce((a, s) => a + s.dur, 0);
