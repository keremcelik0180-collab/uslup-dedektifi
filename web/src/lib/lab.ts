// Laboratuvar: yapıştırılan metin → derlemdeki gibi pasajlar → her pasajın özellikleri → olasılıkların ortalaması
// + Türkçe gerekçeler. Birden çok pasajı ortalamanın etkisi: reports/kesif.md §1 (SONRADAN EKLENDİ; LR tek pasaj
// 0,606 → 5 pasaj 0,739, 10 pasaj 0,790 makro-F1). Model aynı LR'dir.

import featureSpec from '../../../shared/features.json';
import functionWordData from '../../../shared/lexicons/islev_sozcukleri.json';
import kokenData from '../../../shared/lexicons/koken.json';
import { extract, type Lexicon } from './features';
import { model, predict } from './model';
import { normalizeText, words } from './text';

export const MIN_WORDS = 60; // analysis/src/uslup/segment.py DEFAULT_MIN_WORDS
const lexicon: Lexicon = kokenData.girdiler;

export interface Reason {
  id: string;
  ad: string;
  birim: string;
  ne_olcer: string;
  edebi_karsilik: string;
  value: number;
  mean: number;
}

export interface Analysis {
  wordCount: number;
  passages: number;
  period: string;
  probabilities: Record<string, number>;
  /** Pasaj başına tahmin edilen dönem (sırayla). */
  passagePeriods: string[];
  reasons: Reason[];
}

type Spec = Omit<Reason, 'id' | 'value' | 'mean'>;
const specs = new Map<string, Spec>(featureSpec['özellikler'].map((f) => [f.id, f]));
const fwSpec = specs.get('işlev')!;
for (const fw of functionWordData['sözcükler']) {
  const kelime = fw.kelimeler.join('/');
  specs.set(fw.id, { ...fwSpec, ad: fwSpec.ad.replace('{kelime}', kelime) });
}

/** Bir özelliğin Türkçe adı ve açıklamaları (shared/features.json). */
export function describe(id: string): Spec {
  const s = specs.get(id);
  if (!s) throw new Error(`özellik açıklaması yok: ${id}`);
  return s;
}

// segment.py word_count: Python \w+(?:'\w+)* (\w = harf, rakam, alt çizgi).
const SEG_WORD = /[\p{L}\p{N}_]+(?:'[\p{L}\p{N}_]+)*/gu;
export const segmentWordCount = (s: string) => s.match(SEG_WORD)?.length ?? 0;

/** segment.py make_passages: paragraflar ≥ minWords olana dek tek \n ile birleşir; artık sonuncuya eklenir. */
export function makePassages(paragraphs: string[], minWords = MIN_WORDS): string[] {
  const passages: string[] = [];
  let buf: string[] = [];
  let n = 0;
  for (const p of paragraphs) {
    buf.push(p);
    n += segmentWordCount(p);
    if (n >= minWords) {
      passages.push(buf.join('\n'));
      buf = [];
      n = 0;
    }
  }
  if (buf.length && passages.length) passages[passages.length - 1] += '\n' + buf.join('\n');
  return passages;
}

/** Derlem pasajlarıyla aynı biçim; eşik altı metin tek (kısa) pasaj olur. */
export function toPassages(raw: string): string[] {
  const paragraphs = normalizeText(raw).split('\n\n').filter(Boolean);
  const ps = makePassages(paragraphs);
  return ps.length ? ps : paragraphs.length ? [paragraphs.join('\n')] : [];
}

export function analyze(raw: string): Analysis | null {
  const passages = toPassages(raw);
  if (!passages.length) return null;
  const ids = model['özellikler'];
  const classes = model['sınıflar'];
  const feats = passages.map((p) => extract(p, lexicon));
  const preds = feats.map((f) => predict(f));
  const probs = classes.map((c) => preds.reduce((s, p) => s + p.probabilities[c]!, 0) / preds.length);
  const best = probs.indexOf(Math.max(...probs));
  const mean = (id: string) => feats.reduce((s, f) => s + f[id]!, 0) / feats.length;
  // Gerekçe: ortalama özellik değerinin standartlaştırılmış hâli × seçilen dönemin katsayısı (tek pasajda predict ile aynı).
  const w = model['katsayılar'][best]!;
  const reasons = ids
    .map((id, i) => ({ id, i, v: mean(id), c: ((mean(id) - model.ortalama[i]!) / model['ölçek'][i]!) * w[i]! }))
    .sort((a, b) => b.c - a.c)
    .slice(0, 3)
    .map(({ id, i, v }) => ({ ...describe(id), id, value: v, mean: model.ortalama[i]! }));
  return {
    wordCount: passages.reduce((s, p) => s + words(p).length, 0),
    passages: passages.length,
    period: classes[best]!,
    probabilities: Object.fromEntries(classes.map((c, i) => [c, probs[i]!])),
    passagePeriods: preds.map((p) => p.period),
    reasons,
  };
}
