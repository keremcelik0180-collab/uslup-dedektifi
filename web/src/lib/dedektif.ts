// Dedektif: models/dedektif_v1.json'daki pasajlar ve tahminler (analysis/src/uslup/dedektif.py üretir; tahmini yapan
// model pasajın yazarını görmemiştir). Burada hesap yok, yalnız gösterim için dönüştürme.

import data from '../../../models/dedektif_v1.json';
import { describe, type Reason } from './lab';
import { model } from './model';

export interface Passage {
  id: string;
  eser: string;
  yazar: string;
  yil: string;
  kaynak_url: string;
  lisans: string;
  dogru_donem: string;
  metin: string;
  model: {
    aciklama: string;
    donem: string;
    olasiliklar: Record<string, number>;
    gerekceler: { id: string; deger: number; ortalama: number }[];
  };
}

export const passages = data.pasajlar as Passage[];

/** Modelin tanıdığı dönem mi? (Millî Edebiyat değil.) */
export const modelKnows = (donem: string) => model['sınıflar'].includes(donem);

export const reasons = (p: Passage): Reason[] =>
  p.model.gerekceler.map((g) => ({ ...describe(g.id), id: g.id, value: g.deger, mean: g.ortalama }));

/** Fisher–Yates; `rand` testte sabitlenir. */
export function shuffled<T>(xs: readonly T[], rand: () => number = Math.random): T[] {
  const out = [...xs];
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1));
    [out[i], out[j]] = [out[j]!, out[i]!];
  }
  return out;
}
