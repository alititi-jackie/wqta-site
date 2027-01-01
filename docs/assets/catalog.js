'use strict';
const controls = document.querySelector('.catalog-controls');
if (controls) {
  controls.hidden = false;
  const search = document.querySelector('#domain-search');
  const filters = [...document.querySelectorAll('[data-filter]')];
  const cards = [...document.querySelectorAll('.catalog-card')];
  const status = document.querySelector('#domain-result');
  const empty = document.querySelector('.catalog-empty');
  const en = document.documentElement.lang === 'en';
  let category = 'all';
  function apply() {
    const query = search.value.trim().toLowerCase();
    let shown = 0;
    for (const card of cards) {
      card.hidden = !(category === 'all' || card.dataset.categories.split(' ').includes(category)) || !card.textContent.toLowerCase().includes(query);
      if (!card.hidden) shown++;
    }
    status.textContent = en ? shown + ' domains' : '共 ' + shown + ' 个域名';
    empty.hidden = shown !== 0;
  }
  filters.forEach(b => b.addEventListener('click', () => {
    category = b.dataset.filter;
    filters.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
    apply();
  }));
  search.addEventListener('input', apply);
  apply();
}
document.querySelectorAll('[data-copy]').forEach(button => {
  if (!navigator.clipboard) { button.hidden = true; return; }
  button.addEventListener('click', async () => {
    const original = button.textContent;
    try { await navigator.clipboard.writeText(button.dataset.copy); button.textContent = document.documentElement.lang === 'en' ? 'Copied' : '已复制'; }
    catch { button.textContent = document.documentElement.lang === 'en' ? 'Copy failed' : '复制失败'; }
    setTimeout(() => { button.textContent = original; }, 1600);
  });
});
const share = document.querySelector('[data-share]');
if (share && (navigator.share || navigator.clipboard)) {
  share.hidden = false;
  share.addEventListener('click', async () => {
    const status = document.querySelector('.copy-status');
    try {
      if (navigator.share) await navigator.share({title: document.title, url: location.href});
      else { await navigator.clipboard.writeText(location.href); status.textContent = '链接已复制'; }
    } catch (err) { if (err.name !== 'AbortError') status.textContent = '分享失败，请手动复制链接。'; }
  });
}
