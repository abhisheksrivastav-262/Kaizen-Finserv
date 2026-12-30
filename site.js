const nav = document.querySelector('#main-nav');
const menu = document.querySelector('.menu-toggle');
if (menu && nav) {
  menu.addEventListener('click', () => {
    const open = menu.getAttribute('aria-expanded') === 'true';
    menu.setAttribute('aria-expanded', String(!open));
    nav.classList.toggle('open', !open);
  });
  nav.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
    nav.classList.remove('open');
    menu.setAttribute('aria-expanded', 'false');
  }));
}

const dialog = document.querySelector('.enquiry-dialog');
let previousFocus;
if (dialog && typeof dialog.showModal === 'function') {
  document.querySelectorAll('.enquiry-trigger').forEach(link => {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      previousFocus = link;
      const form = dialog.querySelector('form');
      form.reset();
      form.elements.service.value = link.dataset.service;
      dialog.querySelector('#dialog-title').textContent = 'Enquiry · ' + link.dataset.service;
      dialog.showModal();
      document.body.classList.add('dialog-open');
      form.elements.name.focus();
    });
  });
  dialog.querySelector('.dialog-close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    if (event.target === dialog) {
      const rect = dialog.getBoundingClientRect();
      if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
    }
  });
  dialog.addEventListener('close', () => {
    document.body.classList.remove('dialog-open');
    previousFocus?.focus();
  });
}

document.querySelectorAll('.enquiry-form').forEach(form => {
  const service = new URLSearchParams(location.search).get('service');
  if (service && [...form.elements.service.options].some(option => option.value === service)) form.elements.service.value = service;
  form.addEventListener('submit', event => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    const data = new FormData(form);
    const message = ['Kaizen Finserv enquiry', 'Service: ' + data.get('service'), 'Name: ' + data.get('name'), 'Mobile: ' + data.get('phone'), 'Location: ' + data.get('location'), 'Enquiry: ' + (data.get('message') || '—')].join('\n');
    const url = 'https://wa.me/919078925586?text=' + encodeURIComponent(message);
    window.location.assign(url);
  });
});
