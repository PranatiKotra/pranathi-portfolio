/* Apply appearance before styles render, including on direct case-study visits. */
(() => {
  // Establish enhanced navigation before the first paint, avoiding a menu layout jump.
  document.documentElement.classList.add('js');
  let preference;
  try { preference = localStorage.getItem('portfolio-theme'); } catch { /* Optional storage. */ }
  const dark = preference === 'dark' || (preference !== 'light' && matchMedia('(prefers-color-scheme: dark)').matches);
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  const color = document.querySelector('meta[name="theme-color"]');
  if (color) color.content = dark ? '#211D2D' : '#F8F7F4';
})();
