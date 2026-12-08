/* Kumanda landing page: phone scenes, download layout and scroll animations. */
(function () {
  'use strict';
  var root = document.documentElement;
  var R = root.getAttribute('data-img') || 'img/';
  var SW = 1206; // width of the app screenshots
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  function el(cls, css, parent) {
    var e = document.createElement('div');
    e.className = cls;
    for (var k in css) e.style[k] = css[k];
    parent.appendChild(e);
    return e;
  }

  // phone frame with a screenshot: left/top within the stage, w = screen width
  function phone(stage, img, x, y, w) {
    var p = el('phone', { left: x + 'px', top: y + 'px', width: (w + 26) + 'px' }, stage);
    var s = el('screen', {}, p);
    var i = document.createElement('img');
    i.src = R + 'app/' + img; i.alt = ''; i.decoding = 'async';
    s.appendChild(i);
    return { k: w / SW, x: x + 13, y: y + 13 };
  }

  // zoomed crop of the screenshot, centred on its spot (r = [x, y, w, h] in screenshot pixels)
  function pop(stage, ph, img, r, z, kind, dx) {
    var k = ph.k * z, w = r[2] * k, h = r[3] * k;
    var cx = ph.x + (r[0] + r[2] / 2) * ph.k + (dx || 0), cy = ph.y + (r[1] + r[3] / 2) * ph.k;
    return el('pop ' + kind, {
      left: (cx - w / 2) + 'px', top: (cy - h / 2) + 'px', width: w + 'px', height: h + 'px',
      backgroundImage: 'url(' + R + 'app/' + img + ')', backgroundSize: (SW * k) + 'px auto',
      backgroundPosition: (-r[0] * k) + 'px ' + (-r[1] * k) + 'px'
    }, stage);
  }

  // skin card: HD splash art from Riot Data Dragon, cropped around the face
  function card(stage, key, x, y, rot, s) {
    var c = el('card', {
      left: x + 'px', top: y + 'px', width: 250 * s + 'px', height: 330 * s + 'px',
      transform: 'rotate(' + rot + 'deg)', backgroundImage: 'url(' + R + 'skins/ahri-' + key + '.jpg)'
    }, stage);
    c.style.setProperty('--fd', (-Math.random() * 6).toFixed(2) + 's');
    return c;
  }

  // the app's skin tile, rebuilt with HD art on top of its spot in the screenshot
  function popTile(stage, ph, r, z, key, label) {
    var k = ph.k * z, w = r[2] * k, h = r[3] * k;
    var cx = ph.x + (r[0] + r[2] / 2) * ph.k, cy = ph.y + (r[1] + r[3] / 2) * ph.k;
    var t = el('pop panel tile', { left: (cx - w / 2) + 'px', top: (cy - h / 2) + 'px', width: w + 'px', height: h + 'px' }, stage);
    el('art', { backgroundImage: 'url(' + R + 'skins/ahri-' + key + '.jpg)' }, t);
    el('lbl', {}, t).textContent = label;
    return t;
  }

  // gold label sitting on the top edge of a box (right aligned, or centred)
  function tagOn(stage, txt, box, centre) {
    var t = el('tag', {}, stage);
    t.textContent = txt;
    var bl = parseFloat(box.style.left), bw = parseFloat(box.style.width);
    t.style.left = (centre ? bl + (bw - t.offsetWidth) / 2 : bl + bw - t.offsetWidth - 14) + 'px';
    t.style.top = (parseFloat(box.style.top) - t.offsetHeight / 2 - 2) + 'px';
    return t;
  }

  function tap(stage, x, y) { el('tap', { left: (x - 23) + 'px', top: (y - 23) + 'px' }, stage); }

  var SCENES = {
    hero: function (s, T) {
      card(s, 'kda', 410, 40, 8, .62); card(s, 'arc', 414, 330, 6, .58);
      card(s, 'sb', -14, 300, -9, .62); card(s, 'sg', -4, 530, -6, .56);
      var ph = phone(s, '03-champ-select.jpg', 120, 30, 320);
      var pn = pop(s, ph, '03-champ-select.jpg', [0, 683, 604, 140], 1.75, 'panel', -40);
      tagOn(s, T.turn, pn);
      pop(s, ph, '03-champ-select.jpg', [34, 2203, 1141, 138], 1.08, 'button');
      tap(s, ph.x + 940 * ph.k, ph.y + 2272 * ph.k);
    },
    ready: function (s) {
      el('glow', {}, s);
      card(s, 'base', 432, 110, 8, .58); card(s, 'sg', -40, 360, -8, .56);
      var ph = phone(s, '01-ready-check.jpg', 125, 20, 300);
      pop(s, ph, '01-ready-check.jpg', [55, 2127, 1096, 181], 1.12, 'button');
      tap(s, ph.x + 850 * ph.k, ph.y + 2217 * ph.k);
    },
    champ: function (s, T) {
      el('glow', {}, s);
      card(s, 'kda', 432, 90, 8, .58); card(s, 'arc', -40, 390, -8, .56);
      var ph = phone(s, '03-champ-select.jpg', 125, 20, 300);
      var pn = pop(s, ph, '03-champ-select.jpg', [0, 683, 604, 140], 1.7, 'panel', -40);
      tagOn(s, T.turn, pn);
    },
    skins: function (s, T) {
      el('glow', {}, s);
      card(s, 'sb', 432, 80, 8, .58); card(s, 'base', -40, 380, -8, .56);
      var ph = phone(s, '04-skins.jpg', 125, 20, 300);
      var tl = popTile(s, ph, [420, 1220, 365, 447], 1.45, 'kda', 'K/DA Ahri');
      tagOn(s, T.selected, tl, true);
    }
  };

  // each scene is drawn at a fixed width (560) and scaled down to fit its box
  function build(box) {
    var base = 560, fn = SCENES[box.getAttribute('data-scene')];
    if (!fn) return;
    box.textContent = '';
    box.style.height = '';
    var inner = el('scene', { width: base + 'px' }, box);
    fn(inner, { turn: box.getAttribute('data-turn'), selected: box.getAttribute('data-selected') });
    var f = Math.min(1, box.clientWidth / base);
    inner.style.transform = 'translateX(' + ((box.clientWidth - base * f) / 2) + 'px) scale(' + f + ')';
    if (f < 1) box.style.height = (box.clientHeight * f + 40) + 'px';
  }

  var stages = [].slice.call(document.querySelectorAll('[data-scene]'));
  function buildAll() { stages.forEach(build); }

  // the two download blocks sit side by side; once they no longer fit, stack them
  function fitPairs() {
    [].forEach.call(document.querySelectorAll('.pair2'), function (p) {
      p.classList.remove('stack');
      var picks = p.querySelectorAll('.pick');
      var shown = [].filter.call(picks, function (x) { return x.offsetParent !== null; });
      if (shown.length > 1 && shown[0].offsetTop !== shown[shown.length - 1].offsetTop) p.classList.add('stack');
    });
  }

  function layout() { buildAll(); fitPairs(); }
  layout();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(layout);
  var rt, lastW = innerWidth;
  addEventListener('resize', function () {
    if (innerWidth === lastW) return; // mobile URL bar showing/hiding
    lastW = innerWidth;
    clearTimeout(rt); rt = setTimeout(layout, 120);
  });

  // faq: animate open/close
  if (!reduce && Element.prototype.animate) {
    [].forEach.call(document.querySelectorAll('.faq details'), function (d) {
      var sum = d.querySelector('summary'), body = d.querySelector('p'), anim = null;
      function run(from, to, open) {
        d.style.overflow = 'hidden';
        anim = d.animate({ height: [from + 'px', to + 'px'] }, { duration: 320, easing: 'cubic-bezier(.2,.7,.2,1)' });
        if (open && body) body.animate({ opacity: [0, 1], transform: ['translateY(-6px)', 'none'] }, { duration: 320, easing: 'ease-out' });
        anim.onfinish = function () {
          anim = null; d.style.overflow = '';
          if (!open) { d.open = false; d.classList.remove('closing'); }
        };
      }
      sum.addEventListener('click', function (e) {
        e.preventDefault();
        var start = d.offsetHeight;
        if (anim) anim.cancel();
        if (!d.open || d.classList.contains('closing')) {
          d.classList.remove('closing');
          d.open = true;
          run(start, d.offsetHeight, true);
        } else {
          var cs = getComputedStyle(d);
          var end = sum.offsetHeight + parseFloat(cs.paddingTop) + parseFloat(cs.paddingBottom) + parseFloat(cs.borderTopWidth) + parseFloat(cs.borderBottomWidth);
          d.classList.add('closing');
          run(start, end, false);
        }
      });
    });
  }

  // reveal on scroll
  var items = [].slice.call(document.querySelectorAll('[data-reveal]'));
  if (reduce || !('IntersectionObserver' in window)) {
    items.forEach(function (x) { x.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -12% 0px', threshold: 0.08 });
    items.forEach(function (x) { io.observe(x); });
  }
  requestAnimationFrame(function () { root.classList.add('ready'); });
})();
