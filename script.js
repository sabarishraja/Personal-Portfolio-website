{
  const root = document.documentElement;
  // The saved theme is applied by an inline script in <head>, before first paint.
  document.getElementById('theme').addEventListener('click', () => {
    const dark = getComputedStyle(root).colorScheme === 'dark' ||
      (!root.dataset.theme && matchMedia('(prefers-color-scheme: dark)').matches);
    root.dataset.theme = dark ? 'light' : 'dark';
    try { localStorage.setItem('theme', root.dataset.theme); } catch {}
  });

  // Play each block's small animation once, when it first comes into view.
  if ('IntersectionObserver' in window) {
    root.classList.add('js');
    const seen = new IntersectionObserver(entries => {
      for (const e of entries) if (e.isIntersecting) { e.target.classList.add('play'); seen.unobserve(e.target); }
    }, {threshold: 0.35});
    document.querySelectorAll('.media').forEach(m => seen.observe(m));
  }
}
