import { describe as group, expect, it } from 'vitest';
import normFx from '../../../shared/fixtures/normalize.json';
import { analyze, describe, toPassage } from './lab';
import { model } from './model';
import { normalizeText } from './text';

group('normalizeText (Python normalize_text ile aynı)', () => {
  it.each(normFx.vakalar)('$girdi', ({ girdi, beklenen }) => {
    expect(normalizeText(girdi)).toBe(beklenen);
  });
});

group('laboratuvar', () => {
  it('modeldeki her özelliğin Türkçe açıklaması var', () => {
    for (const id of model['özellikler']) expect(describe(id).ad).not.toContain('{kelime}');
    expect(describe('fw_de_da').ad).toBe('“de/da” sıklığı');
  });

  it('paragrafları derlem pasajı gibi tek satır sonuyla birleştirir', () => {
    expect(toPassage('Bir.\n\n\n— İki')).toBe('Bir.\n— İki');
  });

  it('tahmin, olasılıklar ve 3 gerekçe döndürür', () => {
    const a = analyze('Sabah erkenden kalktı ve pencereyi açtı. Deniz durgundu.');
    expect(a.wordCount).toBe(8);
    expect(model['sınıflar']).toContain(a.prediction.period);
    const total = Object.values(a.prediction.probabilities).reduce((x, y) => x + y, 0);
    expect(total).toBeCloseTo(1, 12);
    expect(a.reasons).toHaveLength(3);
    expect(a.reasons.map((r) => r.id)).toEqual(a.prediction.reasons);
  });

  it('işlev sözcüğü gerekçesi kendi id ve adını taşır', () => {
    const fw = 've ve ve ve ve ve ve ve gel ve git ve.';
    const r = analyze(fw).reasons.find((x) => x.id.startsWith('fw_'));
    expect(r, 'bu metinde bir işlev sözcüğü gerekçe olmalı').toBeDefined();
    expect(r!.ad).toMatch(/^“.+” sıklığı$/);
  });
});
