const products = window.interlinkProducts;
const panel = document.querySelector('#product-panel');
const tabs = [...document.querySelectorAll('[data-product]')];

function selectProduct(id, focus = false) {
  const p = products[id];
  if (!p) return;
  tabs.forEach(tab => {
    const selected = tab.dataset.product === id;
    tab.setAttribute('aria-selected', String(selected));
    tab.tabIndex = selected ? 0 : -1;
    if (selected && focus) tab.focus();
  });
  panel.setAttribute('aria-labelledby', `tab-${id}`);
  panel.innerHTML = `<div class="product-copy"><span class="product-code">${p.code}</span><h3>${p.title.replace('\n','<br>')}</h3><p>${p.description}</p><ul>${p.features.map(feature => `<li>${feature}</li>`).join('')}</ul><p class="product-note">${p.note}</p></div><figure class="product-screen"><span class="screen-label ">${p.status}</span><button class="image-button" data-zoom="${p.image}" data-caption="${p.caption}" aria-label="${p.code} 실제 제품 화면 크게 보기"><img src="${p.image}" alt="${p.caption}" width="1600" height="960"></button><figcaption>${p.caption}${p.image ? ' · 누르면 확대됩니다.' : ''}</figcaption></figure>`;
}

tabs.forEach((tab, index) => {
  tab.addEventListener('click', () => selectProduct(tab.dataset.product));
  tab.addEventListener('keydown', event => {
    const moves = { ArrowRight: (index + 1) % tabs.length, ArrowLeft: (index + tabs.length - 1) % tabs.length, Home: 0, End: tabs.length - 1 };
    if (Object.hasOwn(moves, event.key)) {
      event.preventDefault();
      selectProduct(tabs[moves[event.key]].dataset.product, true);
    }
  });
});
document.querySelectorAll('[data-select]').forEach(link => link.addEventListener('click', () => selectProduct(link.dataset.select)));
selectProduct('itp');

const menu = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#navigation');
menu.addEventListener('click', () => {
  const expanded = menu.getAttribute('aria-expanded') !== 'true';
  menu.setAttribute('aria-expanded', String(expanded));
  navigation.classList.toggle('is-open', expanded);
});
navigation.addEventListener('click', event => {
  if (event.target.closest('a')) { menu.setAttribute('aria-expanded', 'false'); navigation.classList.remove('is-open'); }
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape') { menu.setAttribute('aria-expanded', 'false'); navigation.classList.remove('is-open'); }
});

const dialog = document.querySelector('#image-dialog');
document.addEventListener('click', event => {
  const trigger = event.target.closest('[data-zoom]');
  if (!trigger) return;
  const img = document.querySelector('#dialog-image');
  img.src = trigger.dataset.zoom;
  img.alt = trigger.dataset.caption;
  document.querySelector('#image-caption').textContent = trigger.dataset.caption;
  dialog.showModal();
});
document.querySelector('.close-dialog').addEventListener('click', () => dialog.close());
dialog.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
