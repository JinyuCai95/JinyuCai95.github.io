(function () {
  const menu = document.querySelector('#site-nav .hidden-links');
  const button = document.querySelector('#site-nav button');
  if (!menu || !button) return;

  function closeMenu() {
    menu.classList.add('hidden');
    button.classList.remove('close');
    button.setAttribute('aria-expanded', 'false');
  }

  /* The theme restores only one hidden link per resize event. */
  function fitLinks() {
    closeMenu();
    for (let count = menu.childElementCount; count > 0; count--) {
      updateNav();
      if (menu.childElementCount >= count) break;
    }
  }

  button.addEventListener('click', function () {
    button.setAttribute('aria-expanded', String(!menu.classList.contains('hidden')));
  });
  menu.addEventListener('click', closeMenu);
  window.addEventListener('load', fitLinks);
  window.addEventListener('resize', fitLinks);
  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && !menu.classList.contains('hidden')) {
      closeMenu();
      button.focus();
    }
  });
})();
