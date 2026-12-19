<script lang="ts">
  import { analyze, MIN_WORDS } from './lab';
  import { ORNEK } from './ornek';

  // Dönem cetveli: yaklaşık yıllar ders kitabı sınırlarıdır, yalnız görsel yerleşim için.
  const PERIODS = [
    { ad: 'Tanzimat', bas: 1860, son: 1896, renk: 'var(--tanzimat)' },
    { ad: 'Servet-i Fünun', bas: 1896, son: 1901, renk: 'var(--sf)' },
    { ad: 'Erken Cumhuriyet', bas: 1923, son: 1940, renk: 'var(--ec)' },
  ];
  const START = 1860, END = 1940;
  const x = (yil: number) => ((yil - START) / (END - START)) * 100;
  const color = (ad: string) => PERIODS.find((p) => p.ad === ad)?.renk ?? 'var(--murekkep)';

  let text = $state('');
  const result = $derived(text.trim() ? analyze(text) : null);

  const num = (v: number) => v.toLocaleString('tr-TR', { maximumFractionDigits: 1 });
  const pct = (p: number) => `%${Math.round(p * 100)}`;
</script>

<section class="giris">
  <div class="etiket-satiri">
    <label for="metin">Bir düzyazı pasajı yapıştırın</label>
    <button type="button" class="ornek" onclick={() => (text = ORNEK.metin)}>Örnek metinle dene</button>
  </div>
  <textarea id="metin" bind:value={text} rows="9" spellcheck="false"
    placeholder="Bir romandan ya da hikâyeden en az {MIN_WORDS} kelime… Uzun metin pasajlara bölünür; ne kadar uzunsa tahmin o kadar sağlam olur."
  ></textarea>
  {#if text === ORNEK.metin}<p class="kunye">{ORNEK.baslik}, Vikikaynak transkripsiyonu</p>{/if}
</section>

{#if result}
  <section class="sonuc" aria-live="polite" style:--vurgu={color(result.period)}>
    <p class="olcu">
      {result.wordCount} kelime, {result.passages} pasaj
      {#if result.passages > 1}<span>— pasajların olasılıkları ortalandı</span>{/if}
    </p>
    {#if result.wordCount < MIN_WORDS}
      <p class="uyari" role="status">
        Metin {MIN_WORDS} kelimeden kısa. Model 60 kelime ve üzeri pasajlarla eğitildi; bu tahmine güvenmeyin.
      </p>
    {/if}

    <h2>{result.period}</h2>

    <div class="cetvel" role="img" aria-label="Dönem olasılıkları zaman çizgisinde">
      {#each PERIODS as p (p.ad)}
        {@const prob = result.probabilities[p.ad] ?? 0}
        <div class="bant" class:secili={p.ad === result.period}
          style:left="{x(p.bas)}%" style:width="{x(p.son) - x(p.bas)}%" style:--renk={p.renk}>
          <span class="dolgu" style:height="{prob * 100}%"></span>
        </div>
      {/each}
      <span class="bosluk" style:left="{x(1901)}%" style:width="{x(1923) - x(1901)}%">Millî Edebiyat: modelde yok</span>
      {#each [1860, 1880, 1900, 1920, 1940] as yil (yil)}
        <span class="yil" style:left="{x(yil)}%">{yil}</span>
      {/each}
    </div>
    <ul class="olasiliklar">
      {#each PERIODS as p (p.ad)}
        <li style:--renk={p.renk} class:secili={p.ad === result.period}>
          <span class="nokta"></span>{p.ad} <strong>{pct(result.probabilities[p.ad] ?? 0)}</strong>
        </li>
      {/each}
    </ul>

    {#if result.passages > 1}
      <div class="seritler">
        <p>Pasaj pasaj tahmin</p>
        <ol class="serit">
          {#each result.passagePeriods as d, i (i)}
            <li style:background={color(d)} title="{i + 1}. pasaj: {d}"><span class="gizli">{i + 1}. pasaj: {d}</span></li>
          {/each}
        </ol>
      </div>
    {/if}

    <h3>Neden {result.period}? Tahmine en çok iten üç özellik</h3>
    <ol class="gerekceler">
      {#each result.reasons as r (r.id)}
        {@const max = Math.max(r.value, r.mean) * 1.15 || 1}
        <li>
          <p class="ad">{r.ad}</p>
          <div class="kiyas" aria-hidden="true">
            <span class="cizgi"></span>
            <span class="ortalama" style:left="{(r.mean / max) * 100}%"></span>
            <span class="deger" style:left="{(r.value / max) * 100}%"></span>
          </div>
          <p class="sayilar">
            Bu metinde <strong>{num(r.value)}</strong>, derlem ortalaması {num(r.mean)} ({r.birim});
            {r.value >= r.mean ? 'ortalamanın üstünde' : 'ortalamanın altında'}.
          </p>
          <p class="aciklama">{r.ne_olcer} {r.edebi_karsilik}</p>
        </li>
      {/each}
    </ol>
    <p class="not">
      Model, yazarını hiç görmediği tek bir pasajda dönemi her zaman bilemez (makro-F1 0,61; şans 0,33). Aynı eserden
      beş pasaj birleşince 0,74'e, on pasajda 0,79'a çıkıyor. Tahmin bir ipucudur, kesin hüküm değil.
    </p>
  </section>
{/if}

<style>
  .giris { display: grid; gap: 0.6rem; }
  .etiket-satiri { display: flex; justify-content: space-between; align-items: baseline; gap: 1rem; flex-wrap: wrap; }
  label { font: 600 1.05rem/1.3 var(--arayuz); }
  .ornek {
    font: 500 0.9rem var(--arayuz); color: var(--sf); background: none; border: 1px solid currentColor;
    border-radius: 999px; padding: 0.3rem 0.9rem; cursor: pointer;
  }
  .ornek:hover { background: var(--sf); color: white; }
  textarea {
    width: 100%; box-sizing: border-box; resize: vertical; font: 1.05rem/1.7 var(--govde); color: var(--murekkep);
    background: white; border: 1px solid var(--cizgi); border-left: 4px solid var(--murekkep);
    border-radius: 2px; padding: 0.9rem 1.1rem; box-shadow: 0 1px 0 var(--cizgi);
  }
  textarea::placeholder { color: #8893a0; font-style: italic; }
  .kunye { margin: 0; font: 0.85rem var(--arayuz); color: var(--soluk); }

  .sonuc { margin-top: 2.5rem; padding-top: 1.5rem; border-top: 1px solid var(--cizgi); }
  .olcu { font: 0.9rem var(--arayuz); color: var(--soluk); margin: 0; }
  .olcu span { color: var(--soluk); }
  .uyari {
    font: 0.95rem/1.5 var(--arayuz); background: #fff6dc; border-left: 4px solid #c98a00;
    padding: 0.6rem 0.9rem; margin: 0.75rem 0 0;
  }
  h2 {
    font: 700 clamp(2.4rem, 7vw, 3.6rem)/1.05 var(--govde); color: var(--vurgu); margin: 0.6rem 0 1.4rem;
    letter-spacing: -0.01em;
  }

  .cetvel { position: relative; height: 5.5rem; margin: 0 0 1.8rem; border-bottom: 2px solid var(--murekkep); }
  .bant {
    position: absolute; bottom: 0; height: 100%; display: flex; align-items: flex-end;
    background: repeating-linear-gradient(135deg, transparent 0 5px, color-mix(in srgb, var(--renk) 14%, transparent) 5px 6px);
    border: 1px solid color-mix(in srgb, var(--renk) 35%, transparent); border-bottom: 0; box-sizing: border-box;
  }
  .bant.secili { border-color: var(--renk); }
  .dolgu { display: block; width: 100%; background: var(--renk); transition: height 0.5s ease; }
  .bosluk {
    position: absolute; bottom: 0.4rem; text-align: center; font: italic 0.75rem/1.2 var(--arayuz); color: var(--soluk);
  }
  .yil {
    position: absolute; top: 100%; transform: translateX(-50%); margin-top: 0.3rem;
    font: 0.75rem var(--arayuz); color: var(--soluk); font-variant-numeric: tabular-nums;
  }
  .olasiliklar { list-style: none; padding: 0; margin: 2.2rem 0 0; display: flex; flex-wrap: wrap; gap: 0.4rem 1.6rem; font: 0.95rem var(--arayuz); }
  .olasiliklar li { color: var(--soluk); }
  .olasiliklar li.secili { color: var(--murekkep); }
  .olasiliklar strong { color: var(--renk); font-variant-numeric: tabular-nums; }
  .nokta { display: inline-block; width: 0.7rem; height: 0.7rem; background: var(--renk); margin-right: 0.4rem; vertical-align: -0.05rem; }

  .seritler { margin-top: 1.6rem; }
  .seritler p { font: 0.85rem var(--arayuz); color: var(--soluk); margin: 0 0 0.35rem; }
  .serit { list-style: none; display: flex; flex-wrap: wrap; gap: 3px; padding: 0; margin: 0; }
  .serit li { width: 0.9rem; height: 1.4rem; }
  .gizli { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }

  h3 { font: 600 1.15rem/1.3 var(--arayuz); margin: 2.4rem 0 1rem; }
  .gerekceler { list-style: none; padding: 0; margin: 0; display: grid; gap: 1.6rem; }
  .gerekceler li { border-left: 3px solid var(--vurgu); padding-left: 1rem; }
  .gerekceler .ad { font: 700 1.15rem/1.3 var(--govde); margin: 0 0 0.5rem; }
  .kiyas { position: relative; height: 1rem; max-width: 22rem; margin-bottom: 0.4rem; }
  .cizgi { position: absolute; left: 0; right: 0; top: 50%; border-top: 1px solid var(--cizgi); }
  .ortalama, .deger { position: absolute; top: 0; height: 100%; transform: translateX(-50%); }
  .ortalama { width: 2px; background: var(--soluk); }
  .deger { width: 0.8rem; border-radius: 50%; height: 0.8rem; top: 0.1rem; background: var(--vurgu); }
  .sayilar { font: 0.95rem/1.5 var(--arayuz); margin: 0; }
  .aciklama { margin: 0.4rem 0 0; color: #3b4654; line-height: 1.65; max-width: 65ch; }
  .not { margin-top: 2.4rem; font: 0.88rem/1.55 var(--arayuz); color: var(--soluk); max-width: 65ch; }

  @media (prefers-reduced-motion: reduce) { .dolgu { transition: none; } }
</style>
