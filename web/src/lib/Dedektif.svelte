<script lang="ts">
  import Gerekceler from './Gerekceler.svelte';
  import { modelKnows, passages, reasons, shuffled } from './dedektif';
  import { DONEMLER, renk } from './donemler';

  const order = shuffled(passages);
  let index = $state(0);
  let guess = $state<string | null>(null);
  let score = $state({ sen: 0, model: 0, modelSoru: 0, toplam: 0 });

  const p = $derived(order[index % order.length]!);
  const pct = (x: number) => `%${Math.round(x * 100)}`;

  function choose(d: string) {
    if (guess) return;
    guess = d;
    score.toplam++;
    if (d === p.dogru_donem) score.sen++;
    if (modelKnows(p.dogru_donem)) {
      score.modelSoru++;
      if (p.model.donem === p.dogru_donem) score.model++;
    }
  }
  function next() {
    guess = null;
    index++;
    document.getElementById('pasaj')?.focus();
  }
</script>

<section class="oyun">
  <p class="skor" aria-live="polite">
    Sen <strong>{score.sen}/{score.toplam}</strong>
    <span>Model <strong>{score.model}/{score.modelSoru}</strong> (yalnız tanıdığı dönemlerde)</span>
  </p>

  <blockquote id="pasaj" tabindex="-1">
    {#each p.metin.split('\n') as satir, i (i)}<p>{satir}</p>{/each}
  </blockquote>

  <p class="soru">Bu pasaj hangi dönemden?</p>
  <div class="secenekler" role="group" aria-label="Dönem seçenekleri">
    {#each DONEMLER as d (d)}
      <button type="button" style:--renk={renk(d)} disabled={guess !== null}
        class:dogru={guess && d === p.dogru_donem} class:yanlis={guess === d && d !== p.dogru_donem}
        onclick={() => choose(d)}>{d}</button>
    {/each}
  </div>

  {#if guess}
    <div class="cevap" aria-live="polite" style:--vurgu={renk(p.model.donem)}>
      <h2 style:color={renk(p.dogru_donem)}>
        {guess === p.dogru_donem ? 'Doğru bildin.' : `Cevap: ${p.dogru_donem}.`}
      </h2>
      <p class="kunye">
        {p.yazar}, <cite>{p.eser}</cite>{p.yil ? ` (${p.yil})` : ''}.
        <a href={p.kaynak_url} target="_blank" rel="noopener">Vikikaynak</a>, {p.lisans}
      </p>

      <h3>Model ne dedi?</h3>
      <p>
        <strong style:color={renk(p.model.donem)}>{p.model.donem}</strong>
        {#if !modelKnows(p.dogru_donem)}
          — model Millî Edebiyat'ı tanımıyor (bu dönemden derlemde ikinci yazar yok); metni bildiği dönemlerden en çok
          buna benzetti.
        {:else if p.model.donem === p.dogru_donem}
          — model de doğru bildi.
        {:else}
          — model yanıldı.
        {/if}
      </p>
      <ul class="olasiliklar">
        {#each Object.entries(p.model.olasiliklar).sort((a, b) => b[1] - a[1]) as [d, x] (d)}
          <li style:--renk={renk(d)}>
            <span class="ad">{d}</span><span class="cubuk"><span style:width="{x * 100}%"></span></span>
            <span class="yuzde">{pct(x)}</span>
          </li>
        {/each}
      </ul>
      <p class="model-not">{p.model.aciklama}.</p>

      <h3>Üç ipucu: modeli {p.model.donem} demeye iten özellikler</h3>
      <Gerekceler reasons={reasons(p)} />

      <button type="button" class="sonraki" onclick={next}>Sonraki pasaj</button>
    </div>
  {/if}
</section>

<style>
  .oyun { display: grid; gap: 1.2rem; }
  .skor { margin: 0; font: 0.95rem var(--arayuz); display: flex; gap: 1.5rem; flex-wrap: wrap; }
  .skor span { color: var(--soluk); }
  blockquote {
    margin: 0; background: white; border: 1px solid var(--cizgi); border-left: 4px solid var(--murekkep);
    padding: 1.1rem 1.4rem; font: 1.08rem/1.75 var(--govde);
  }
  blockquote p { margin: 0 0 0.6rem; }
  blockquote p:last-child { margin: 0; }
  .soru { margin: 0.4rem 0 0; font: 600 1.05rem var(--arayuz); }
  .secenekler { display: grid; grid-template-columns: repeat(auto-fit, minmax(9.5rem, 1fr)); gap: 0.6rem; }
  .secenekler button {
    font: 600 1rem/1.2 var(--govde); padding: 0.85rem 0.6rem; cursor: pointer; background: white; color: var(--renk);
    border: 2px solid var(--renk); border-radius: 3px;
  }
  .secenekler button:hover:not(:disabled) { background: var(--renk); color: white; }
  .secenekler button:disabled { cursor: default; opacity: 0.45; }
  .secenekler button.dogru { opacity: 1; background: var(--renk); color: white; }
  .secenekler button.yanlis { opacity: 1; text-decoration: line-through; }

  .cevap { border-top: 1px solid var(--cizgi); padding-top: 1.2rem; }
  h2 { font: 700 clamp(1.8rem, 5vw, 2.4rem)/1.15 var(--govde); margin: 0 0 0.3rem; }
  .kunye { margin: 0; font: 0.9rem var(--arayuz); color: var(--soluk); }
  .kunye a { color: inherit; }
  h3 { font: 600 1.1rem/1.3 var(--arayuz); margin: 2rem 0 0.6rem; }
  .olasiliklar { list-style: none; padding: 0; margin: 0.6rem 0 0; display: grid; gap: 0.35rem; font: 0.9rem var(--arayuz); }
  .olasiliklar li { display: grid; grid-template-columns: 9.5rem 1fr 3rem; align-items: center; gap: 0.6rem; }
  .cubuk { background: var(--cizgi); height: 0.7rem; }
  .cubuk span { display: block; height: 100%; background: var(--renk); }
  .yuzde { text-align: right; font-variant-numeric: tabular-nums; }
  .model-not { font: 0.85rem var(--arayuz); color: var(--soluk); margin: 0.5rem 0 0; }
  .sonraki {
    margin-top: 2rem; font: 600 1rem var(--arayuz); padding: 0.75rem 1.4rem; cursor: pointer;
    background: var(--murekkep); color: white; border: 0; border-radius: 3px;
  }
</style>
