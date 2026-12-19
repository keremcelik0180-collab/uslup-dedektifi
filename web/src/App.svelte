<script lang="ts">
  import Dedektif from './lib/Dedektif.svelte';
  import Laboratuvar from './lib/Laboratuvar.svelte';

  let mod = $state<'dedektif' | 'laboratuvar'>('dedektif');
</script>

<main>
  <header>
    <h1>Üslup Dedektifi</h1>
    <nav aria-label="Mod">
      <button type="button" aria-pressed={mod === 'dedektif'} onclick={() => (mod = 'dedektif')}>Dedektif</button>
      <button type="button" aria-pressed={mod === 'laboratuvar'} onclick={() => (mod = 'laboratuvar')}>Laboratuvar</button>
    </nav>
    {#if mod === 'dedektif'}
      <p>
        Bir pasaj okuyun ve hangi edebî döneme ait olduğunu tahmin edin. Sonra modelin ne dediğini ve hangi dil
        özelliklerine baktığını görün. Pasajlar modelin eğitimde hiç görmediği yazar ve eserlerden.
      </p>
    {:else}
      <p>
        Bir pasajı yapıştırın; cümle uzunluğundan Arapça-Farsça kelime oranına kadar 55 dil özelliğine bakarak
        Tanzimat, Servet-i Fünun ya da Erken Cumhuriyet düzyazısına benzeyip benzemediğini söyleyelim.
        Metin bilgisayarınızdan çıkmaz.
      </p>
    {/if}
  </header>
  {#if mod === 'dedektif'}<Dedektif />{:else}<Laboratuvar />{/if}
</main>

<style>
  :global(:root) {
    --kagit: #f4f6f9;
    --murekkep: #1b2430;
    --soluk: #5d6876;
    --cizgi: #d5dbe3;
    --tanzimat: #8c2f39;
    --sf: #1f5faf;
    --me: #9a6312;
    --ec: #3e7b4f;
    --govde: 'Palatino Linotype', 'Book Antiqua', Palatino, 'Iowan Old Style', Georgia, serif;
    --arayuz: 'Segoe UI Variable Text', 'Segoe UI', system-ui, sans-serif;
  }
  :global(body) { margin: 0; background: var(--kagit); color: var(--murekkep); font: 1.05rem/1.7 var(--govde); }
  :global(:focus-visible) { outline: 3px solid var(--sf); outline-offset: 2px; }
  main { max-width: 44rem; margin: 0 auto; padding: 3rem 1.25rem 4rem; }
  header { margin-bottom: 2rem; }
  h1 { font: 700 clamp(2rem, 5vw, 2.6rem)/1.1 var(--govde); margin: 0 0 1rem; letter-spacing: -0.015em; }
  nav { display: flex; gap: 0; margin-bottom: 1.2rem; border-bottom: 2px solid var(--cizgi); }
  nav button {
    font: 600 1rem var(--arayuz); padding: 0.5rem 1.1rem; background: none; border: 0; cursor: pointer;
    color: var(--soluk); border-bottom: 3px solid transparent; margin-bottom: -2px;
  }
  nav button[aria-pressed='true'] { color: var(--murekkep); border-bottom-color: var(--murekkep); }
  header p { margin: 0; color: #3b4654; max-width: 60ch; }
</style>
