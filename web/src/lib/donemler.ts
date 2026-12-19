// Dönem adları (model ve authors.csv ile aynı yazım) ve arayüz renkleri (App.svelte :root değişkenleri).
export const DONEMLER = ['Tanzimat', 'Servet-i Fünun', 'Millî Edebiyat', 'Erken Cumhuriyet'] as const;
const RENK: Record<string, string> = {
  Tanzimat: 'var(--tanzimat)',
  'Servet-i Fünun': 'var(--sf)',
  'Millî Edebiyat': 'var(--me)',
  'Erken Cumhuriyet': 'var(--ec)',
};
export const renk = (ad: string) => RENK[ad] ?? 'var(--murekkep)';
