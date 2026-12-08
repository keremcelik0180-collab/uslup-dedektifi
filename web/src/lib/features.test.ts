// Python ile aynı elle doğrulanmış fixture'lar (shared/fixtures/). Tolerans 1e-9 (CLAUDE.md).
import { describe, expect, it } from 'vitest';
import textFx from '../../../shared/fixtures/metin.json';
import featFx from '../../../shared/fixtures/ozellikler.json';
import snapshot from '../../../shared/fixtures/ozellikler_anlik.json';
import realLexicon from '../../../shared/lexicons/koken.json';
import { extract, featureIds, origin, type Lexicon } from './features';
import { sentences, trLower, words } from './text';

const TOL = 1e-9;

describe('metin kuralları', () => {
  it.each(textFx.tr_lower)('trLower($girdi)', ({ girdi, beklenen }) => {
    expect(trLower(girdi)).toBe(beklenen);
  });
  it.each(textFx.words)('words($girdi)', ({ girdi, beklenen }) => {
    expect(words(girdi)).toEqual(beklenen);
  });
  it.each(textFx.sentences)('sentences($girdi)', ({ girdi, beklenen }) => {
    expect(sentences(girdi)).toEqual(beklenen);
  });
});

type Case = { ad: string; metin: string; 'sıfır'?: boolean; 'kelime_sayısı'?: number; beklenen?: Record<string, number> };

describe('özellikler', () => {
  const cases = featFx.vakalar as Case[];
  it.each(cases)('$ad', (c) => {
    const got = extract(c.metin, featFx['sözlük']);
    expect(Object.keys(got)).toEqual(featureIds);
    if (c['kelime_sayısı'] !== undefined) expect(words(c.metin).length).toBe(c['kelime_sayısı']);
    if (c['sıfır']) expect(Object.values(got).every((v) => v === 0)).toBe(true);
    for (const [fid, want] of Object.entries(c.beklenen ?? {})) {
      expect(Math.abs(got[fid]! - want), `${fid}: ${got[fid]} ≠ ${want}`).toBeLessThanOrEqual(TOL);
    }
  });

  type Snap = { kaynak: string; 'sözlük': string; metin: string; 'çıktı': Record<string, number> };
  const snapCases = (snapshot.vakalar as Snap[]).map((s, i) => ({ ...s, i }));
  it.each(snapCases)('Python anlık görüntüsüyle aynı: #$i $kaynak', (s) => {
    const lex: Lexicon = s['sözlük'] === 'fixture' ? featFx['sözlük'] : realLexicon.girdiler;
    const got = extract(s.metin, lex);
    expect(Object.keys(got)).toEqual(snapshot['özellikler']);
    for (const fid of snapshot['özellikler']) {
      expect(Math.abs(got[fid]! - s['çıktı'][fid]!), `${fid}: ${got[fid]} ≠ ${s['çıktı'][fid]}`).toBeLessThanOrEqual(TOL);
    }
  });

  it('köken: önce tam eşleşme, sonra en uzun gövde', () => {
    const lex = { adam: 'arapça', 'adamakıllı': 'türkçe', kalp: 'arapça' };
    expect(origin('adamakıllı', lex)).toBe('türkçe');
    expect(origin('adamlar', lex)).toBe('arapça');
    expect(origin('Kalbimizde', lex)).toBe('arapça');
    expect(origin('kal', lex)).toBeNull();
  });
});
