// Laboratuvar: yapıştırılan metin → pasaj biçimi → özellikler → tahmin + Türkçe gerekçeler.

import featureSpec from '../../../shared/features.json';
import functionWordData from '../../../shared/lexicons/islev_sozcukleri.json';
import kokenData from '../../../shared/lexicons/koken.json';
import { extract, type Lexicon } from './features';
import { model, predict, type Prediction } from './model';
import { normalizeText, words } from './text';

export const MIN_WORDS = 60;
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
  prediction: Prediction;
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

/** Derlem pasajlarıyla aynı biçim: normalize, paragraflar tek \n ile (analysis/src/uslup/segment.py). */
export function toPassage(raw: string): string {
  return normalizeText(raw).replaceAll('\n\n', '\n');
}

export function analyze(raw: string): Analysis {
  const passage = toPassage(raw);
  const features = extract(passage, lexicon);
  const prediction = predict(features);
  const ids = model['özellikler'];
  const reasons = prediction.reasons.map((id) => ({
    ...describe(id), // önce: features.json'daki 'işlev' girdisinin id'si asıl id'yi ezmesin
    id,
    value: features[id]!,
    mean: model.ortalama[ids.indexOf(id)]!,
  }));
  return { wordCount: words(passage).length, prediction, reasons };
}
