import { describe, expect, it } from 'vitest';
import { modelKnows, passages, reasons, shuffled } from './dedektif';
import { DONEMLER } from './donemler';

describe('dedektif verisi', () => {
  it('her pasajın doğru dönemi seçeneklerde, gerekçeleri açıklanabilir', () => {
    expect(passages.length).toBeGreaterThan(0);
    for (const p of passages) {
      expect(DONEMLER).toContain(p.dogru_donem);
      expect(modelKnows(p.model.donem)).toBe(true);
      expect(reasons(p)).toHaveLength(3);
      expect(p.kaynak_url).toMatch(/^https:\/\/tr\.wikisource\.org\//);
    }
  });

  it('Millî Edebiyat modelin tanıdığı bir dönem değil', () => {
    expect(modelKnows('Millî Edebiyat')).toBe(false);
    expect(modelKnows('Servet-i Fünun')).toBe(true);
  });

  it('karıştırma elemanları korur', () => {
    let s = 1;
    const rand = () => ((s = (s * 16807) % 2147483647) / 2147483647);
    const xs = [1, 2, 3, 4, 5, 6];
    expect(shuffled(xs, rand).sort()).toEqual(xs);
  });
});
