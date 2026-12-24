// Native links still work without JavaScript. Keep a shared section when switching.
const languageLinks = document.querySelectorAll('.language-bar a');
function keepSection() {
  const hash = window.location.hash;
  const target = hash && document.getElementById(hash.slice(1));
  languageLinks.forEach(link => { link.hash = target ? hash : ''; });
}
keepSection();
window.addEventListener('hashchange', keepSection);
