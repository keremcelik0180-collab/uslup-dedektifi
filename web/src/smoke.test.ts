import { describe, expect, it } from 'vitest';

describe('ortam', () => {
  it('Türkçe yerel ayarla küçük harfe çevirir', () => {
    // Ileride özellik çıkarımında bu davranışa güveneceğiz; ortamın desteklediğini doğrula.
    expect('IĞDIR İZMİR'.toLocaleLowerCase('tr-TR')).toBe('ığdır izmir');
  });
});
