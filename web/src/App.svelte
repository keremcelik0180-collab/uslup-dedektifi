<script lang="ts">
  import Laboratuvar from './lib/Laboratuvar.svelte';
</script>

<main>
  <header>
    <h1>Üslup Dedektifi</h1>
    <p>
      Bir pasajı yapıştırın; cümle uzunluğundan Arapça-Farsça kelime oranına kadar 55 dil özelliğine bakarak
      Tanzimat, Servet-i Fünun ya da Erken Cumhuriyet düzyazısına benzeyip benzemediğini söyleyelim.
      Metin bilgisayarınızdan çıkmaz.
    </p>
  </header>
  <Laboratuvar />
</main>

<style>
  :global(:root) {
    --kagit: #f4f6f9;
    --murekkep: #1b2430;
    --soluk: #5d6876;
    --cizgi: #d5dbe3;
    --tanzimat: #8c2f39;
    --sf: #1f5faf;
    --ec: #3e7b4f;
    --govde: 'Palatino Linotype', 'Book Antiqua', Palatino, 'Iowan Old Style', Georgia, serif;
    --arayuz: 'Segoe UI Variable Text', 'Segoe UI', system-ui, sans-serif;
  }
  :global(body) { margin: 0; background: var(--kagit); color: var(--murekkep); font: 1.05rem/1.7 var(--govde); }
  :global(:focus-visible) { outline: 3px solid var(--sf); outline-offset: 2px; }
  main { max-width: 44rem; margin: 0 auto; padding: 3rem 1.25rem 4rem; }
  header { margin-bottom: 2rem; }
  h1 { font: 700 clamp(2rem, 5vw, 2.6rem)/1.1 var(--govde); margin: 0 0 0.75rem; letter-spacing: -0.015em; }
  header p { margin: 0; color: #3b4654; max-width: 60ch; }
</style>
