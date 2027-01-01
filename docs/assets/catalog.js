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
