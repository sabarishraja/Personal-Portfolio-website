const menuButton = document.querySelector('.menu-button');
const menuLinks = document.querySelector('.nav-links');

if (menuButton && menuLinks) {
  menuButton.addEventListener('click', () => {
    const isOpen = menuButton.getAttribute('aria-expanded') === 'true';
    menuButton.setAttribute('aria-expanded', String(!isOpen));
    menuLinks.classList.toggle('open', !isOpen);
  });

  menuLinks.addEventListener('click', (event) => {
    if (event.target.closest('a')) {
      menuButton.setAttribute('aria-expanded', 'false');
      menuLinks.classList.remove('open');
    }
  });
}
