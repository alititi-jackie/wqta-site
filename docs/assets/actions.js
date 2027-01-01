'use strict';
(() => {
  const ui = window.OpenAAUI;
  const en = document.documentElement.lang === 'en';
  const result = ok => ui.toast(ok ? (en ? 'Copied' : '已复制') : (en ? 'Copy failed. Please copy manually.' : '复制失败，请手动复制。'));
  document.querySelectorAll('[data-copy]').forEach(button => {
    button.addEventListener('click', async () => result(await ui.copyText(button.dataset.copy)));
  });
  document.querySelectorAll('[data-share]').forEach(button => {
    button.hidden = false;
    button.addEventListener('click', async () => {
      await ui.share({title:document.title,url:location.href}, result);
    });
  });
})();
