// Diojen selaus: skaalaus ikkunaan, näppäimet, napit, pyyhkäisy ja osoitteen #numero.
(function () {
  'use strict';

  var kangas = document.getElementById('kangas');
  var diat = Array.prototype.slice.call(kangas.querySelectorAll(':scope > section'));
  var ohjaimet = document.getElementById('ohjaimet');
  var laskuri = document.getElementById('laskuri');
  var nykyinen = -1;
  var piilotus = null;
  var vahaLiike = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (vahaLiike) {
    // Piirrosten sisäinen liike pois: elementit jäävät omille paikoilleen.
    kangas.querySelectorAll('animate, animateTransform, animateMotion, set').forEach(function (el) { el.remove(); });
  }

  function skaalaa() {
    var mitta = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
    kangas.style.setProperty('--mitta', String(mitta));
  }

  function nayta(indeksi, paivitaOsoite) {
    indeksi = Math.max(0, Math.min(diat.length - 1, indeksi));
    if (indeksi === nykyinen) { return; }
    if (nykyinen >= 0) { diat[nykyinen].classList.remove('nyt'); }
    nykyinen = indeksi;
    var dia = diat[nykyinen];
    dia.classList.add('nyt');
    // Piirroksen oma animaatio alkaa alusta aina, kun dia tulee näkyviin.
    dia.querySelectorAll('svg').forEach(function (svg) {
      if (typeof svg.setCurrentTime === 'function') { svg.setCurrentTime(0); }
    });
    laskuri.textContent = (nykyinen + 1) + ' / ' + diat.length;
    if (paivitaOsoite !== false) { history.replaceState(null, '', '#' + (nykyinen + 1)); }
  }

  function osoitteesta() {
    var numero = parseInt(location.hash.replace('#', ''), 10);
    return isNaN(numero) ? 0 : numero - 1;
  }

  function seuraava() { nayta(nykyinen + 1); }
  function edellinen() { nayta(nykyinen - 1); }

  function kokoNaytto() {
    if (document.fullscreenElement) { document.exitFullscreen(); }
    else if (document.documentElement.requestFullscreen) { document.documentElement.requestFullscreen(); }
  }

  function naytaOhjaimet() {
    ohjaimet.classList.add('nakyy');
    clearTimeout(piilotus);
    piilotus = setTimeout(function () { ohjaimet.classList.remove('nakyy'); }, 2500);
  }

  document.addEventListener('keydown', function (e) {
    if (e.ctrlKey || e.metaKey || e.altKey) { return; }
    var painikkeessa = e.target && e.target.tagName === 'BUTTON';
    switch (e.key) {
      case 'ArrowRight': case 'ArrowDown': case 'PageDown': seuraava(); break;
      case ' ': case 'Enter': if (painikkeessa) { return; } seuraava(); break;
      case 'ArrowLeft': case 'ArrowUp': case 'PageUp': case 'Backspace': edellinen(); break;
      case 'Home': nayta(0); break;
      case 'End': nayta(diat.length - 1); break;
      case 'f': case 'F': kokoNaytto(); break;
      default: return;
    }
    e.preventDefault();
  });

  // Napsautus: vasen kolmannes vie taaksepäin, muu eteenpäin.
  document.getElementById('nayttamo').addEventListener('click', function (e) {
    if (e.clientX < window.innerWidth / 3) { edellinen(); } else { seuraava(); }
  });

  var alkuX = null;
  document.addEventListener('touchstart', function (e) { alkuX = e.touches[0].clientX; naytaOhjaimet(); }, { passive: true });
  document.addEventListener('touchend', function (e) {
    if (alkuX === null) { return; }
    var ero = e.changedTouches[0].clientX - alkuX;
    alkuX = null;
    if (Math.abs(ero) > 50) { if (ero < 0) { seuraava(); } else { edellinen(); } }
  }, { passive: true });

  document.getElementById('edellinen').addEventListener('click', edellinen);
  document.getElementById('seuraava').addEventListener('click', seuraava);
  document.getElementById('koko').addEventListener('click', kokoNaytto);
  document.addEventListener('mousemove', naytaOhjaimet);
  window.addEventListener('resize', skaalaa);
  window.addEventListener('hashchange', function () { nayta(osoitteesta(), false); });

  skaalaa();
  nayta(osoitteesta(), false);
  naytaOhjaimet();
})();
