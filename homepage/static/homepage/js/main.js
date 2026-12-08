document.addEventListener('DOMContentLoaded', () => {
  const menuButton = document.querySelector('.navbar-toggler');
  const menu = document.querySelector('#siteNavigation');
  if (menuButton && menu) {
    menuButton.addEventListener('click', () => {
      const opened = menu.classList.toggle('show');
      menuButton.setAttribute('aria-expanded', String(opened));
    });
  }
});
