// Türkçe metin kuralları — shared/spec/metin_kurallari.md uygulaması.
// Python karşılığı: analysis/src/uslup/text.py. İki taraf shared/fixtures/metin.json'da aynı sonucu verir.

const LETTER = /^\p{L}$/u;
const SENT_END = '.!?…';
const SENT_CLOSE = '"\')';
const JOINERS = "'-";
const CIRCUMFLEX: Record<string, string> = { â: 'a', î: 'i', û: 'u', Â: 'A', Î: 'I', Û: 'U' };

export const ABBREVIATIONS = new Set('Dr Prof Doç Av Yrd Bkz bkz vs vb No s S M Mme Mlle Mr'.split(' '));

export function isLetter(c: string): boolean {
  return LETTER.test(c);
}

export function trLower(s: string): string {
  let out = '';
  for (const c of s.replaceAll('I', 'ı').replaceAll('İ', 'i')) {
    const low = c.toLowerCase();
    out += [...low].length === 1 ? low : c;
  }
  return out;
}

// analysis/src/uslup/normalize.py normalize_text'in birebir karşılığı (kurallar ve sıra orada); fixture: normalize.json.
const INVISIBLE = /[\u00ad\u200b\u200c\u200d\u2060\ufeff]/g;
const SPACES = /[\u00a0\u1680\u2000-\u200a\u202f\u205f\u3000\t]/g;
const DQUOTES = /[\u201c\u201d\u201e\u00ab\u00bb\u2033]/g;
const SQUOTES = /[\u2018\u2019\u201a\u2032`]/g;
const DASHES = /[–—―]|(?<!-)--(?!-)/g;
const SPACED_HYPHEN = /(?:(?<=\s)|^)-(?=\s)/gmu;
const LEADING_HYPHEN = /^-(?=[\p{L}\p{Nl}\p{No}])/u; // Python [^\W\d_]
const DOTS = /\.{3,}/g;
const SPACE_BEFORE_PUNCT = / +(?=[,.;:!?…])/g;
const MULTISPACE = / {2,}/g;
const PARA_SPLIT = /\n\s*\n/u;

export function normalizeText(text: string): string {
  const t = text
    .normalize('NFC')
    .replace(INVISIBLE, '')
    .replaceAll('\r\n', '\n')
    .replaceAll('\r', '\n')
    .replace(SPACES, ' ')
    .replace(DQUOTES, '"')
    .replace(SQUOTES, "'")
    .replace(DASHES, '—')
    .replace(DOTS, '…');
  const paragraphs: string[] = [];
  for (const block of t.split(PARA_SPLIT)) {
    const p = block
      .split('\n')
      .map((line) => line.trim())
      .join(' ')
      .replace(MULTISPACE, ' ')
      .trim()
      .replace(SPACED_HYPHEN, '—')
      .replace(LEADING_HYPHEN, '— ')
      .replace(SPACE_BEFORE_PUNCT, '');
    if (p) paragraphs.push(p);
  }
  return paragraphs.join('\n\n');
}

export function stripCircumflex(s: string): string {
  let out = '';
  for (const c of s) out += CIRCUMFLEX[c] ?? c;
  return out;
}

/** Spesifikasyon §4: harf dizileri; iki yanı harf olan tek ' ya da - kelimeyi bölmez. */
export function words(text: string): string[] {
  const cs = [...text];
  const n = cs.length;
  const result: string[] = [];
  let i = 0;
  while (i < n) {
    if (!isLetter(cs[i]!)) {
      i++;
      continue;
    }
    let j = i;
    while (j < n) {
      if (isLetter(cs[j]!)) j++;
      else if (JOINERS.includes(cs[j]!) && j + 1 < n && isLetter(cs[j + 1]!) && j > i) j++;
      else break;
    }
    result.push(cs.slice(i, j).join(''));
    i = j;
  }
  return result;
}

export function letterCount(word: string): number {
  let n = 0;
  for (const c of word) if (isLetter(c)) n++;
  return n;
}

function lastWord(s: string): string {
  const w = words(s);
  return w.length ? w[w.length - 1]! : '';
}

const isSpace = (c: string) => /^\s$/u.test(c);

/** Spesifikasyon §6. Kelime içermeyen parçalar atılır. */
export function sentences(text: string): string[] {
  const result: string[] = [];
  for (const paraStr of text.split('\n\n')) {
    const p = [...paraStr];
    const n = p.length;
    let start = 0;
    let i = 0;
    while (i < n) {
      if (SENT_END.includes(p[i]!)) {
        let j = i;
        while (j < n && SENT_END.includes(p[j]!)) j++;
        while (j < n && SENT_CLOSE.includes(p[j]!)) j++;
        const atBreak = j === n || isSpace(p[j]!);
        const before = p.slice(start, i).join('');
        const abbrev = j - i === 1 && p[i] === '.' && ABBREVIATIONS.has(lastWord(before)) && !before.endsWith(' ');
        if (atBreak && !abbrev) {
          result.push(p.slice(start, j).join('').trim());
          start = j;
        }
        i = j;
      } else {
        i++;
      }
    }
    result.push(p.slice(start).join('').trim());
  }
  return result.filter((s) => words(s).length > 0);
}
