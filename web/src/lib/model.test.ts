// Python (sklearn) çıktısıyla aynı olasılık ve gerekçe. Tolerans 1e-9 (CLAUDE.md).
import { describe, expect, it } from 'vitest';
import fx from '../../../shared/fixtures/model_tahmin.json';
import { featureIds } from './features';
import { model, predict } from './model';

type Case = { 'özellikler': Record<string, number>; 'olasılıklar': Record<string, number>; tahmin: string; 'gerekçe': string[] };

describe('dönem modeli', () => {
  it('model özellik sırası TS özellik çıkarımıyla aynı', () => {
    expect(model['özellikler']).toEqual(featureIds);
    expect(fx.model).toBe(model.ad);
  });

  const cases = (fx.vakalar as Case[]).map((c, i) => ({ ...c, i }));
  it.each(cases)('Python ile aynı: #$i', (c) => {
    const got = predict(c['özellikler']);
    expect(got.period).toBe(c.tahmin);
    for (const [cls, p] of Object.entries(c['olasılıklar'])) {
      expect(Math.abs(got.probabilities[cls]! - p)).toBeLessThanOrEqual(1e-9);
    }
    expect(got.reasons).toEqual(c['gerekçe']);
  });

  it('eksik özellikte hata verir', () => {
    expect(() => predict({})).toThrow(/özellik eksik/);
  });
});
