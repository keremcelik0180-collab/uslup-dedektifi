<script lang="ts">
  import { analyze, MIN_WORDS } from './lab';

  let text = $state('');
  const result = $derived(text.trim() ? analyze(text) : null);
  const ranked = $derived(
    result ? Object.entries(result.prediction.probabilities).sort((a, b) => b[1] - a[1]) : [],
  );

  const num = (x: number) => x.toLocaleString('tr-TR', { maximumFractionDigits: 1 });
  const pct = (p: number) => `%${Math.round(p * 100)}`;
</script>

<section>
  <label for="metin">Bir düzyazı pasajı yapıştırın</label>
  <textarea id="metin" bind:value={text} rows="10" placeholder="Metni buraya yapıştırın…"></textarea>

  {#if result}
    <p class="sayac">{result.wordCount} kelime</p>
    {#if result.wordCount < MIN_WORDS}
      <p class="uyari" role="status">
        Metin çok kısa ({MIN_WORDS} kelimeden az). Tahmin güvenilir olmayabilir; model 200–300 kelimelik pasajlarla eğitildi.
      </p>
    {/if}

    <h2>Tahmin: {result.prediction.period}</h2>
    <ul class="olasiliklar">
      {#each ranked as [period, p] (period)}
        <li>
          <span class="ad">{period}</span>
          <span class="cubuk"><span style:width="{p * 100}%"></span></span>
          <span class="yuzde">{pct(p)}</span>
        </li>
      {/each}
    </ul>

    <h3>Neden bu dönem? En etkili 3 özellik</h3>
    <ol class="gerekceler">
      {#each result.reasons as r (r.id)}
        <li>
          <strong>{r.ad}</strong>: bu metinde {num(r.value)}, derlem ortalaması {num(r.mean)}
          <span class="birim">({r.birim})</span> — ortalamanın {r.value >= r.mean ? 'üstünde' : 'altında'}.
          <p>{r.ne_olcer} {r.edebi_karsilik}</p>
        </li>
      {/each}
    </ol>
    <p class="not">
      Model, yazarını hiç görmediği metinlerde dönemi her zaman doğru bilmez (makro-F1 0,61; şans 0,33).
      Tahmin bir ipucudur, kesin hüküm değil.
    </p>
  {/if}
</section>

<style>
  section { display: grid; gap: 0.75rem; }
  label { font-weight: 600; }
  textarea { width: 100%; font: inherit; padding: 0.6rem; box-sizing: border-box; resize: vertical; }
  .sayac, .birim, .not { color: #555; font-size: 0.9rem; }
  .uyari { background: #fff4d6; border-left: 4px solid #d99a00; padding: 0.5rem 0.75rem; margin: 0; }
  h2 { margin: 0.5rem 0 0; }
  .olasiliklar { list-style: none; padding: 0; margin: 0; display: grid; gap: 0.35rem; }
  .olasiliklar li { display: grid; grid-template-columns: 10rem 1fr 3rem; align-items: center; gap: 0.5rem; }
  .cubuk { background: #e6e6e6; height: 0.9rem; border-radius: 3px; overflow: hidden; }
  .cubuk span { display: block; height: 100%; background: #6b3fa0; }
  .yuzde { text-align: right; font-variant-numeric: tabular-nums; }
  .gerekceler { display: grid; gap: 0.6rem; padding-left: 1.25rem; }
  .gerekceler p { margin: 0.2rem 0 0; color: #333; }
</style>
