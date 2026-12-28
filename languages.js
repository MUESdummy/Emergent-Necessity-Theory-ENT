// Native links still work without JavaScript. Keep a shared section when switching.
const languageLinks = document.querySelectorAll('.language-bar a');
function keepSection() {
  const hash = window.location.hash;
  // Only the home menus own this legacy shortcut. Glossaries have their own #seri.
  if (hash === '#seri') {
    const guide = document.querySelector('body.home a[data-seri-guide]');
    if (guide) {
      const destination = new URL(guide.href);
      destination.search = window.location.search;
      window.location.replace(destination.href);
      return;
    }
  }
  const target = hash && document.getElementById(hash.slice(1));
  languageLinks.forEach(link => { link.hash = target ? hash : ''; });
}
keepSection();
window.addEventListener('hashchange', keepSection);
