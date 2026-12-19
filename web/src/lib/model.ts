// Dönem tahmini — analysis/src/uslup/export.py'nin dışa aktardığı LR (Python eşi: export.predict_proba,
// gerekçe: evaluate.top_contributions). İki taraf shared/fixtures/model_tahmin.json'da aynı sonucu verir.

import modelData from '../../../models/donem_lr_v1.json';

export interface Model {
  ad: string;
  'özellikler': string[];
  'sınıflar': string[];
  ortalama: number[];
  'ölçek': number[];
  'katsayılar': number[][];
  sabit: number[];
}

export interface Prediction {
  period: string;
  probabilities: Record<string, number>;
  /** Tahmin edilen döneme en çok iten özellikler (standartlaştırılmış değer × katsayı), büyükten küçüğe. */
  reasons: string[];
}

export const model = modelData as Model;

export function predict(features: Record<string, number>, m: Model = model, k = 3): Prediction {
  const ids = m['özellikler'];
  const classes = m['sınıflar'];
  if (m['katsayılar'].length !== classes.length) throw new Error('model çok sınıflı olmalı');
  const z = ids.map((id, i) => {
    const v = features[id];
    if (v === undefined) throw new Error(`özellik eksik: ${id}`);
    return (v - m.ortalama[i]!) / m['ölçek'][i]!;
  });
  const scores = m['katsayılar'].map((w, c) => z.reduce((s, zi, i) => s + zi * w[i]!, 0) + m.sabit[c]!);
  const max = Math.max(...scores);
  const exps = scores.map((s) => Math.exp(s - max));
  const total = exps.reduce((a, b) => a + b, 0);
  const probs = exps.map((e) => e / total);
  const best = probs.indexOf(Math.max(...probs));
  const w = m['katsayılar'][best]!;
  const reasons = ids
    .map((id, i) => ({ id, c: z[i]! * w[i]! }))
    .sort((a, b) => b.c - a.c) // kararlı sıralama: eşitlikte özellik sırası (Python'daki stable argsort)
    .slice(0, k)
    .map((r) => r.id);
  return {
    period: classes[best]!,
    probabilities: Object.fromEntries(classes.map((c, i) => [c, probs[i]!])),
    reasons,
  };
}
