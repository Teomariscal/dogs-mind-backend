/* Entrada a la beta sobre la maqueta de BeVirtual.
   Se inyecta DESPUES de la hidratacion de Next para no romperla y es idempotente.
   Dos cosas:
     1. boton discreto en la cabecera de todas las paginas
     2. capitulo "Canile - Protectoras" en la pagina de profesionales, con su boton */
(function () {
  var EN = location.pathname.indexOf('/en') === 0;
  /* la app entra en el idioma de la pagina desde la que se llega */
  var DESTINO = '/beta.html?lang=' +
    (location.pathname.indexOf('/it') === 0 ? 'it' : EN ? 'en' : 'es') + '#protectoras';
  var IT = location.pathname.indexOf('/it') === 0;
  var DESTINO_IT = '/beta.html#protectoras';

  var T = IT ? {
    cta: 'Entra nella beta',
    eyebrow: 'Beta aperta \u2014 ancora in costruzione',
    h2: 'Canile \u00b7 Rifugi',
    p: 'Il modulo per canili e rifugi. Ogni cane ha la sua scheda d\u2019ingresso e venti prove di risposta agli stimoli da cui esce il suo indice di adottabilit\u00e0; lo stesso test si ripete settimane dopo, cos\u00ec l\u2019indice diventa una serie e mostra se il cane \u00e8 migliorato. Oltre a questo: il profilo del candidato all\u2019adozione, l\u2019incrocio tra cane e candidato, la consulenza comportamentale e il piano di esercizi per il personale del centro.',
    nota: 'Pensato per portatile o computer.'
  } : EN ? {
    cta: 'Enter the beta',
    eyebrow: 'Open beta — not finished yet',
    h2: 'Canile · Shelters',
    p: 'The module for shelters and kennels. Each dog gets an intake record and twenty response-to-stimulus tests that produce its adoptability index; the same test is repeated weeks later, so the index becomes a series and shows whether the dog has improved. On top of that: the adopter profile, the pairing between dog and candidate, the behaviour consultation and the exercise plan for the staff of the centre.',
    nota: 'Designed for laptop or desktop.'
  } : {
    cta: 'Entra en la beta',
    eyebrow: 'Beta abierta — todavía en construcción',
    h2: 'Canile · Protectoras',
    p: 'El módulo para protectoras y caniles. Cada perro tiene su ficha de entrada y veinte pruebas de respuesta a estímulos de las que sale su índice de adoptabilidad; el mismo test se repite semanas después, así que el índice es una serie y enseña si el perro ha mejorado. Encima de eso: el perfil del candidato a adoptar, el emparejamiento entre perro y candidato, la consulta de conducta y el plan de ejercicios para el personal del centro.',
    nota: 'Pensado para portátil u ordenador.'
  };

  var BASE = 'inline-flex items-center justify-center rounded-cta px-5 py-2.5 ' +
             'font-sans text-sm font-medium transition-[opacity,translate] duration-300 ' +
             'hover:-translate-y-0.5 hover:opacity-90';

  function boton(solido) {
    var a = document.createElement('a');
    a.href = DESTINO;
    a.className = BASE + (solido ? ' bg-accent-primary text-on-accent'
                                 : ' border border-line text-ink hover:bg-surface');
    a.textContent = T.cta;
    return a;
  }

  /* El selector de idioma: la maqueta trae IT apagado. Se enciende AQUI, despues de
     hidratar, para no tocar lo que React vuelve a pintar. Tres idiomas en las tres rutas. */
  function idiomas() {
    var p = location.pathname.replace(/\/$/, '');
    var MAPA = [
      { es: '/',             en: '/en',               it: '/it' },
      { es: '/particulares', en: '/en/families',      it: '/it/famiglie' },
      { es: '/profesionales',en: '/en/professionals', it: '/it/professionisti' },
      { es: '/empresa',      en: '/en/company',       it: '/it/azienda' }
    ];
    var fila = null;
    for (var i = 0; i < MAPA.length; i++) {
      if (p === MAPA[i].es || p === MAPA[i].en || p === MAPA[i].it) { fila = MAPA[i]; break; }
    }
    if (!fila) fila = MAPA[0];
    var actual = IT ? 'it' : EN ? 'en' : 'es';
    var cajas = document.querySelectorAll('[aria-label="Idioma"], [aria-label="Lingua"], [aria-label="Language"]');
    for (var c = 0; c < cajas.length; c++) {
      var caja = cajas[c];
      if (caja.getAttribute('data-idiomas') === actual) continue;
      caja.setAttribute('data-idiomas', actual);
      var hijos = caja.children, orden = ['es', 'en', 'it'];
      for (var j = 0; j < hijos.length && j < 3; j++) {
        var lado = orden[j], viejo = hijos[j];
        var nodo = document.createElement(lado === actual ? 'span' : 'a');
        nodo.className = 'px-2 py-1 text-xs font-medium tracking-[0.12em] uppercase rounded-cta ' +
                         (lado === actual ? 'bg-surface text-ink' : 'text-muted hover:text-ink');
        nodo.textContent = lado.toUpperCase();
        if (lado !== actual) nodo.href = fila[lado];
        viejo.parentNode.replaceChild(nodo, viejo);
      }
    }
  }

  function cabecera() {
    var tienda = document.querySelector('header a[href*="apps.apple.com"]');
    if (!tienda) return;
    var caja = tienda.parentNode;
    if (!caja || !caja.parentNode) return;
    if (caja.parentNode.querySelector('[data-beta-cabecera]')) return;
    var d = document.createElement('div');
    d.className = 'hidden sm:block';
    d.setAttribute('data-beta-cabecera', '1');
    d.appendChild(boton(false));
    caja.parentNode.insertBefore(d, caja);
  }

  function capitulo() {
    var ancla = document.getElementById('proximo');
    if (!ancla) return;
    if (document.getElementById('canile-protectoras')) return;
    var s = document.createElement('section');
    s.id = 'canile-protectoras';
    s.setAttribute('data-seccion', '');
    s.className = 'bg-surface py-band';
    s.innerHTML =
      '<div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8"><div class="mx-auto max-w-2xl">' +
      '<p class="font-sans text-xs font-medium tracking-[0.14em] text-accent-text uppercase"></p>' +
      '<h2 class="mt-5 font-display text-3xl tracking-h2 text-ink sm:text-4xl"></h2>' +
      '<p class="mt-6 text-lg text-body"></p>' +
      '<div class="mt-8 flex flex-col items-start gap-3"></div>' +
      '</div></div>';
    var ps = s.querySelectorAll('p');
    ps[0].textContent = T.eyebrow;
    s.querySelector('h2').textContent = T.h2;
    ps[1].textContent = T.p;
    var caja = s.querySelector('div.mt-8');
    caja.appendChild(boton(true));
    var nota = document.createElement('p');
    nota.className = 'text-sm text-muted';
    nota.textContent = T.nota;
    caja.appendChild(nota);
    ancla.parentNode.insertBefore(s, ancla.nextSibling);
  }

  /* Michele Visone entra en la fila del equipo, con el mismo molde. */
  function equipo() {
    var ref = document.querySelector('img[src="/img/av-odette.jpg"]');
    if (!ref) return;
    var li = ref.closest('li');
    if (!li || !li.parentNode) return;
    var ul = li.parentNode;
    if (ul.querySelector('[data-michele]')) return;
    var nuevo = li.cloneNode(true);
    nuevo.setAttribute('data-michele', '1');
    /* el clon no pasa por el vigilante de aparicion, asi que se le quita
       el gancho: con data-entra se quedaba a opacidad 0 para siempre. */
    nuevo.removeAttribute('data-entra');
    nuevo.style.opacity = '1';
    nuevo.style.transform = 'none';
    var img = nuevo.querySelector('img');
    img.src = '/img/av-michele.jpg';
    img.setAttribute('alt', 'Michele Visone');
    img.removeAttribute('srcset');
    var ps = nuevo.querySelectorAll('p');
    ps[0].textContent = 'Michele Visone';
    ps[1].textContent = IT
      ? 'Oltre 30 anni di esperienza nel mondo del cane. Fondatore di Dog Park e di diversi canili nel Sud Italia \u00b7 Napoli, Italia'
      : EN
      ? '30+ years in the dog world. Founder of Dog Park and multiple shelters in southern Italy \u00b7 Naples, Italy'
      : '+ de 30 a\u00f1os de experiencia en el mundo del perro. Fundador de Dog Park y M\u00faltiples Protectoras en el Sur de Italia \u00b7 N\u00e1poles, Italia';
    ul.appendChild(nuevo);
    /* cuatro caben a dos y a cuatro, no a tres */
    ul.className = ul.className.replace('sm:grid-cols-3', 'sm:grid-cols-2 lg:grid-cols-4');
  }

  /* Michele tambien en el equipo completo, con sus palabras y nada mas. */
  function equipoCompleto() {
    var seccion = document.getElementById('quien-firma');
    if (!seccion) return;
    var ref = seccion.querySelector('img[src="/img/odette.jpg"]');
    if (!ref) return;
    var tarjeta = ref.closest('article');
    if (!tarjeta || !tarjeta.parentNode) return;
    var rejilla = tarjeta.parentNode;
    if (rejilla.querySelector('[data-michele]')) return;
    var nuevo = tarjeta.cloneNode(true);
    nuevo.setAttribute('data-michele', '1');
    nuevo.removeAttribute('data-entra');
    nuevo.style.opacity = '1';
    nuevo.style.transform = 'none';
    var img = nuevo.querySelector('img');
    img.src = '/img/michele.jpg';
    img.setAttribute('alt', 'Michele Visone');
    img.removeAttribute('srcset');
    nuevo.querySelector('h3').textContent = 'Michele Visone';
    var ps = nuevo.querySelectorAll('p');
    ps[0].textContent = IT
      ? 'Oltre 30 anni di esperienza nel mondo del cane \u00b7 Napoli, Italia'
      : EN
      ? '30+ years in the dog world \u00b7 Naples, Italy'
      : '+ de 30 a\u00f1os de experiencia en el mundo del perro \u00b7 N\u00e1poles, Italia';
    ps[1].textContent = IT
      ? 'Fondatore di Dog Park e di diversi canili nel Sud Italia'
      : EN
      ? 'Founder of Dog Park and multiple shelters in southern Italy'
      : 'Fundador de Dog Park y M\u00faltiples Protectoras en el Sur de Italia';
    /* la tarjeta de Odette no trae tercer parrafo; si lo trajera, fuera */
    for (var i = 2; i < ps.length; i++) ps[i].parentNode.removeChild(ps[i]);
    rejilla.appendChild(nuevo);
    rejilla.className = rejilla.className.replace('lg:grid-cols-3', 'sm:grid-cols-2 lg:grid-cols-4');
  }

  /* Founder 13-dic-2026: Michele tambien en "Quien firma el metodo", con
     sus palabras: *"Aporta sus mas de 30 anos de experiencia en gestion de
     protectoras de animales - canili"*. */
  function firmaMichele() {
    var lis = document.querySelectorAll('li.py-5');
    var ancla = null;
    for (var i = 0; i < lis.length; i++) {
      if (/Odette Abramovich/.test(lis[i].textContent)) ancla = lis[i];
      if (lis[i].hasAttribute('data-michele-firma')) return;
    }
    if (!ancla || !ancla.parentNode) return;
    var li = ancla.cloneNode(true);
    li.setAttribute('data-michele-firma', '1');
    li.removeAttribute('data-entra');
    li.style.opacity = '1';
    li.style.transform = 'none';
    var ps = li.querySelectorAll('p');
    ps[0].textContent = 'Michele Visone';
    ps[1].textContent = IT
      ? 'Fondatore di Dog Park e di diversi canili nel Sud Italia \u00b7 Napoli, Italia'
      : EN
      ? 'Founder of Dog Park and several shelters in southern Italy \u00b7 Naples, Italy'
      : 'Fundador de Dog Park y m\u00faltiples protectoras en el sur de Italia \u00b7 N\u00e1poles, Italia';
    ps[2].textContent = IT
      ? 'Porta i suoi oltre 30 anni di esperienza nella gestione dei canili.'
      : EN
      ? 'Brings his 30+ years of experience managing animal shelters \u00b7 canili.'
      : 'Aporta sus m\u00e1s de 30 a\u00f1os de experiencia en gesti\u00f3n de protectoras de animales \u00b7 canili.';
    for (var j = 3; j < ps.length; j++) ps[j].parentNode.removeChild(ps[j]);
    ancla.parentNode.appendChild(li);
  }

  /* Founder 13-dic-2026: *"el link de descarga en App Store pone tambien
     descarga en Google Play y lo enlazas con el link de Google Play"*. */
  function googlePlay() {
    var tienda = document.querySelector('header a[href*="apps.apple.com"]');
    if (!tienda || document.querySelector('[data-play]')) return;
    var play = tienda.cloneNode(true);
    play.setAttribute('data-play', '1');
    play.href = 'https://play.google.com/store/apps/details?id=net.thedogsmind.app';
    play.textContent = IT ? 'Scarica su Google Play'
      : EN ? 'Get it on Google Play' : 'Descargar en Google Play';
    play.removeAttribute('data-entra');
    play.style.opacity = '1';
    play.style.transform = 'none';
    play.style.background = 'transparent';
    play.style.color = '#06d6f0';
    play.style.border = '1px solid #06b6d4';
    play.style.marginLeft = '10px';
    if (tienda.parentNode) tienda.parentNode.insertBefore(play, tienda.nextSibling);
  }

  /* En italiano e ingles quedaban enlaces que caian en la pagina espanola
     /particulares#... (medido 13-dic-2026). Se llevan a la suya. */
  function enlacesDelIdioma() {
    if (!IT && !EN) return;
    var destino = IT ? '/it/famiglie' : '/en/families';
    /* El selector de idioma NO se toca: sus enlaces tienen que seguir
       llevando a la version espanola (13-dic-2026: por tocarlos, el chip ES
       de las paginas italianas apuntaba a la propia pagina italiana). */
    function esDelSelector(el) {
      if (/^(ES|EN|IT)$/i.test((el.textContent || '').trim())) return true;
      var p = el.parentElement;
      for (var k = 0; k < 4 && p; k++, p = p.parentElement) {
        var et = (p.getAttribute && (p.getAttribute('aria-label') || '')) || '';
        if (/^(idioma|lingua|language)$/i.test(et.trim())) return true;
      }
      return false;
    }
    var links = document.querySelectorAll('a[href^="/particulares"]');
    for (var i = 0; i < links.length; i++) {
      if (esDelSelector(links[i])) continue;
      links[i].setAttribute('href', links[i].getAttribute('href').replace('/particulares', destino));
    }
    var pro = document.querySelectorAll('a[href^="/profesionales"]');
    var dp = IT ? '/it/professionisti' : '/en/professionals';
    for (var j = 0; j < pro.length; j++) {
      if (esDelSelector(pro[j])) continue;
      pro[j].setAttribute('href', pro[j].getAttribute('href').replace('/profesionales', dp));
    }
  }

  function pon() { idiomas(); cabecera(); capitulo(); equipo(); equipoCompleto(); firmaMichele(); googlePlay(); enlacesDelIdioma(); }

  /* Enlaces viejos: beta.thedogsmind.net/#protectoras llevaba a la app. */
  var atajos = { protectoras: 1, match: 1, refugio: 1, educacion: 1 };
  var h = (location.hash || '').replace('#', '').toLowerCase();
  if (atajos[h] && location.pathname === '/') {
    location.replace('/beta.html#' + h);
    return;
  }

  /* Nada se toca ANTES de que React hidrate: si no, su comparacion con el HTML
     del servidor falla (error 418) y la pagina se vuelve a pintar entera.
     Senal fiable de que ya hidrato: React cuelga __reactFiber$ de los nodos. */
  function hidratado() {
    var n = document.querySelector('header') || document.body;
    if (!n) return false;
    for (var k in n) if (k.indexOf('__reactFiber$') === 0) return true;
    return false;
  }

  function arranca() {
    var esperas = 0;
    var espera = setInterval(function () {
      if (hidratado() || ++esperas > 120) {   /* 12 s de techo */
        clearInterval(espera);
        pon();
        var n = 0, t = setInterval(function () { pon(); if (++n > 24) clearInterval(t); }, 250);
      }
    }, 100);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arranca);
  else arranca();
  window.addEventListener('popstate', function () { setTimeout(pon, 300); });
})();
