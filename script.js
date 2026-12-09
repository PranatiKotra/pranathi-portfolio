/* All content is static HTML; JavaScript enhances controls only. */
document.documentElement.classList.add('js');
const menuToggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('.site-nav');
function closeMenu() {
  nav?.classList.remove('open');
  menuToggle?.setAttribute('aria-expanded', 'false');
}
menuToggle?.addEventListener('click', () => {
  const open = menuToggle.getAttribute('aria-expanded') !== 'true';
  menuToggle.setAttribute('aria-expanded', String(open));
  nav?.classList.toggle('open', open);
});
nav?.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && nav?.classList.contains('open')) { closeMenu(); menuToggle?.focus(); }
});
const themeButton = document.querySelector('.theme-toggle');
function setTheme(dark) {
  document.body.classList.toggle('dark-mode', dark);
  if (themeButton) {
    themeButton.setAttribute('aria-pressed', String(dark));
    themeButton.textContent = dark ? 'Light appearance' : 'Dark appearance';
  }
}
try { setTheme(localStorage.getItem('portfolio-theme') === 'dark'); } catch { setTheme(false); }
themeButton?.addEventListener('click', () => {
  const dark = !document.body.classList.contains('dark-mode');
  setTheme(dark);
  try { localStorage.setItem('portfolio-theme', dark ? 'dark' : 'light'); } catch { /* Storage is optional. */ }
});
const layers = {
  bronze: ['Start with the source.', 'Bronze preserves ingested data as the foundation for downstream transformations.'],
  silver: ['Give the data structure.', 'Silver selects and refines fields so downstream queries have a consistent shape.'],
  gold: ['Make the data useful.', 'Gold groups the refined data into analytical tables for questions such as call counts and average delay.']
};
document.querySelectorAll('[data-layer]').forEach((button, index) => {
  button.addEventListener('click', () => {
    document.querySelectorAll('[data-layer]').forEach(other => other.setAttribute('aria-pressed', String(other === button)));
    const description = document.querySelector('#layer-description');
    const [title, body] = layers[button.dataset.layer];
    if (description) {
      const strong = document.createElement('strong'); strong.textContent = title;
      description.replaceChildren(strong, document.createTextNode(' ' + body));
    }
    const count = document.querySelector('.figure-header .mono');
    if (count) count.textContent = `0${index + 1} / 03`;
  });
});
const tabs = Array.from(document.querySelectorAll('[role="tab"]'));
function selectTab(tab) {
  tabs.forEach(other => {
    const selected = other === tab;
    other.setAttribute('aria-selected', String(selected)); other.tabIndex = selected ? 0 : -1;
    const panel = document.getElementById(other.getAttribute('aria-controls'));
    if (panel) panel.hidden = !selected;
  });
}
tabs.forEach((tab, index) => {
  tab.addEventListener('click', () => selectTab(tab));
  tab.addEventListener('keydown', event => {
    let next;
    if (event.key === 'ArrowRight') next = tabs[(index + 1) % tabs.length];
    if (event.key === 'ArrowLeft') next = tabs[(index + tabs.length - 1) % tabs.length];
    if (event.key === 'Home') next = tabs[0];
    if (event.key === 'End') next = tabs[tabs.length - 1];
    if (next) { event.preventDefault(); selectTab(next); next.focus(); }
  });
});
if (tabs.length) selectTab(tabs[0]);
const contactForm = document.getElementById('contactForm');
contactForm?.addEventListener('submit', event => {
  event.preventDefault(); if (!contactForm.reportValidity()) return;
  const email = document.getElementById('senderEmail').value.trim();
  const type = document.getElementById('contactType').value;
  const message = document.getElementById('contactMessage').value.trim();
  const status = document.getElementById('form-status');
  if (!message) { status.textContent = 'Please add a message before opening your draft.'; document.getElementById('contactMessage').focus(); return; }
  const body = `Hello Pranathi,\n\nType: ${type}\nMy email: ${email}\n\n${message}\n`;
  window.location.href = `mailto:pranatikotra@gmail.com?subject=${encodeURIComponent(type + ' inquiry from portfolio')}&body=${encodeURIComponent(body)}`;
  status.textContent = 'Your email app has been requested. If no draft opens, email pranatikotra@gmail.com directly.';
});
document.querySelector('[data-print]')?.addEventListener('click', () => window.print());
