<script lang="ts">
  import type { Reason } from './lab';

  let { reasons }: { reasons: Reason[] } = $props();
  const num = (v: number) => v.toLocaleString('tr-TR', { maximumFractionDigits: 1 });
</script>

<ol class="gerekceler">
  {#each reasons as r (r.id)}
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

<style>
  .gerekceler { list-style: none; padding: 0; margin: 0; display: grid; gap: 1.6rem; }
  li { border-left: 3px solid var(--vurgu); padding-left: 1rem; }
  .ad { font: 700 1.15rem/1.3 var(--govde); margin: 0 0 0.5rem; }
  .kiyas { position: relative; height: 1rem; max-width: 22rem; margin-bottom: 0.4rem; }
  .cizgi { position: absolute; left: 0; right: 0; top: 50%; border-top: 1px solid var(--cizgi); }
  .ortalama, .deger { position: absolute; top: 0; height: 100%; transform: translateX(-50%); }
  .ortalama { width: 2px; background: var(--soluk); }
  .deger { width: 0.8rem; border-radius: 50%; height: 0.8rem; top: 0.1rem; background: var(--vurgu); }
  .sayilar { font: 0.95rem/1.5 var(--arayuz); margin: 0; }
  .aciklama { margin: 0.4rem 0 0; color: #3b4654; line-height: 1.65; max-width: 65ch; }
</style>
