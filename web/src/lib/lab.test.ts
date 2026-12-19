import { describe as group, expect, it } from 'vitest';
import normFx from '../../../shared/fixtures/normalize.json';
import pasFx from '../../../shared/fixtures/pasajlar.json';
import { analyze, describe, makePassages, segmentWordCount, toPassages } from './lab';
import { model, predict } from './model';
import { extract } from './features';
import kokenData from '../../../shared/lexicons/koken.json';
import { normalizeText } from './text';

group('normalizeText (Python normalize_text ile aynı)', () => {
  it.each(normFx.vakalar)('$girdi', ({ girdi, beklenen }) => {
    expect(normalizeText(girdi)).toBe(beklenen);
  });
});

group('pasaj bölme (Python segment.py ile aynı)', () => {
  it.each(pasFx.vakalar)('$ad', (c) => {
    expect(c.paragraflar.map(segmentWordCount)).toEqual(c.kelime_sayilari);
    expect(makePassages(c.paragraflar)).toEqual(c.pasajlar);
  });
});

group('laboratuvar', () => {
  it('modeldeki her özelliğin Türkçe açıklaması var', () => {
    for (const id of model['özellikler']) expect(describe(id).ad).not.toContain('{kelime}');
    expect(describe('fw_de_da').ad).toBe('“de/da” sıklığı');
  });

  it('eşik altı metin tek pasaj, paragraflar tek satır sonuyla', () => {
    expect(toPassages('Bir.\n\n\n— İki')).toEqual(['Bir.\n— İki']);
    expect(analyze('  \n ')).toBeNull();
  });

  it('tek pasajda tahmin ve gerekçeler predict ile aynı', () => {
    const text = 'Sabah erkenden kalktı ve pencereyi açtı. Deniz durgundu.';
    const a = analyze(text)!;
    const p = predict(extract(toPassages(text)[0]!, kokenData.girdiler));
    expect(a.passages).toBe(1);
    expect(a.wordCount).toBe(8);
    expect(a.period).toBe(p.period);
    for (const c of model['sınıflar']) expect(a.probabilities[c]).toBeCloseTo(p.probabilities[c]!, 12);
    expect(a.reasons.map((r) => r.id)).toEqual(p.reasons);
  });

  it('uzun metin pasajlara bölünür, olasılıklar ortalanır', () => {
    const text = pasFx.vakalar[0]!.paragraflar.join('\n\n');
    const a = analyze(text)!;
    expect(a.passages).toBe(8);
    expect(a.passagePeriods).toHaveLength(8);
    const total = Object.values(a.probabilities).reduce((x, y) => x + y, 0);
    expect(total).toBeCloseTo(1, 12);
  });

  it('işlev sözcüğü gerekçesi kendi id ve adını taşır', () => {
    const r = analyze('ve ve ve ve ve ve ve ve gel ve git ve.')!.reasons.find((x) => x.id.startsWith('fw_'));
    expect(r, 'bu metinde bir işlev sözcüğü gerekçe olmalı').toBeDefined();
    expect(r!.ad).toMatch(/^“.+” sıklığı$/);
  });
});
