// Pasaj özellikleri — shared/spec/ozellikler.md uygulaması.
// Python karşılığı: analysis/src/uslup/features.py. İki taraf shared/fixtures/ozellikler.json'da aynı sonucu verir.

import featureSpec from '../../../shared/features.json';
import functionWordData from '../../../shared/lexicons/islev_sozcukleri.json';
import { letterCount, sentences, stripCircumflex, trLower, words } from './text';

export type Origin = 'türkçe' | 'arapça' | 'farsça' | 'diğer';
export type Lexicon = Record<string, string>;
export interface FunctionWord {
  id: string;
  forms: Set<string>;
}

const MATTR_WINDOW = 50;
const LONG_WORD = 10;
const STEM_MIN = 4;
const STEM_MAX_SUFFIX = 6;
const HARDEN: Record<string, string> = { b: 'p', c: 'ç', d: 't', ğ: 'k' };
const IZAFET_TAILS = new Set(['ı', 'i', 'u', 'ü', 'yı', 'yi', 'yu', 'yü']);
const AR_PATTERN = /(?:iyyet|iyet|iyat|ıyat|hane|perver|engiz|zade)\p{L}{0,5}$/u;
const MEKTE = /m(?:ekte|akta|ekde|akda)(?![pb])/u;
const PUNCT: [string, string][] = [
  ['p_virgul', ','], ['p_noktali_virgul', ';'], ['p_iki_nokta', ':'], ['p_uc_nokta', '…'],
  ['p_unlem', '!'], ['p_soru', '?'], ['p_tire', '—'], ['p_tirnak', '"'],
];

export const key = (w: string) => stripCircumflex(trLower(w));

export const functionWords: FunctionWord[] = functionWordData['sözcükler'].map((e) => ({
  id: e.id,
  forms: new Set(e.kelimeler.map(key)),
}));

export const featureIds: string[] = featureSpec['özellikler'].flatMap((f) =>
  f.id === 'işlev' ? functionWords.map((fw) => fw.id) : [f.id],
);

const len = (s: string) => [...s].length;

function base(k: string): string {
  for (const sep of ["'", '-']) {
    const at = k.indexOf(sep);
    if (at >= 0) k = k.slice(0, at);
  }
  return k;
}

/** Spesifikasyon §Köken: tam eşleşme, yoksa en uzun gövde (yumuşamayla). */
export function origin(word: string, lexicon: Lexicon): string | null {
  const k = [...base(key(word))];
  const whole = k.join('');
  if (whole in lexicon) return lexicon[whole]!;
  const low = Math.max(STEM_MIN, k.length - STEM_MAX_SUFFIX);
  for (let length = k.length - 1; length >= low; length--) {
    const prefix = k.slice(0, length).join('');
    if (prefix in lexicon) return lexicon[prefix]!;
    const hard = HARDEN[k[length - 1]!];
    if (hard) {
      const e = k.slice(0, length - 1).join('') + hard;
      if (e in lexicon) return lexicon[e]!;
    }
  }
  return null;
}

function mattr(keys: string[]): number {
  const n = keys.length;
  if (n === 0) return 0;
  if (n < MATTR_WINDOW) return new Set(keys).size / n;
  let total = 0;
  for (let i = 0; i <= n - MATTR_WINDOW; i++) total += new Set(keys.slice(i, i + MATTR_WINDOW)).size / MATTR_WINDOW;
  return total / (n - MATTR_WINDOW + 1);
}

function countChar(text: string, ch: string): number {
  let n = 0;
  for (const c of text) if (c === ch) n++;
  return n;
}

/** Normalize edilmiş bir pasajın özellikleri, featureIds sırasıyla. */
export function extract(text: string, lexicon: Lexicon, fws: FunctionWord[] = functionWords): Record<string, number> {
  const ws = words(text);
  const n = ws.length;
  const keys = ws.map(key);
  const per100 = (count: number) => (n ? (100 * count) / n : 0);
  const count = <T>(xs: T[], pred: (x: T) => boolean) => xs.reduce((a, x) => a + (pred(x) ? 1 : 0), 0);

  const sents = sentences(text);
  const out: Record<string, number> = {};
  out.cumle_uzunlugu = sents.length ? sents.reduce((a, s) => a + words(s).length, 0) / sents.length : 0;
  out.kelime_uzunlugu = n ? ws.reduce((a, w) => a + letterCount(w), 0) / n : 0;
  out.uzun_kelime = per100(count(ws, (w) => letterCount(w) >= LONG_WORD));
  out.mattr = mattr(keys);
  for (const [fid, ch] of PUNCT) out[fid] = per100(countChar(text, ch));
  const allFw = new Set<string>();
  for (const fw of fws) for (const f of fw.forms) allFw.add(f);
  for (const fw of fws) out[fw.id] = per100(count(keys, (k) => fw.forms.has(k)));
  const origins = ws.map((w, i) => (allFw.has(keys[i]!) ? null : origin(w, lexicon)));
  out.koken_ar_fa = per100(count(origins, (o) => o === 'arapça' || o === 'farsça'));
  out.koken_diger = per100(count(origins, (o) => o === 'diğer'));
  out.ek_izafet = per100(
    count(keys, (k) => k.includes('-') && IZAFET_TAILS.has(k.slice(k.lastIndexOf('-') + 1))),
  );
  out.ek_arapca_kalip = per100(count(keys, (k) => len(k) >= 6 && AR_PATTERN.test(k)));
  out.ek_mekte = per100(count(keys, (k) => MEKTE.test(k)));
  return out;
}
