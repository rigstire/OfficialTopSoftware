// Robots page v3: scroll reveal, counting spec readouts, drawn hologram, particle sky,
// click-to-load videos, phone buy bar. No libraries. Everything is skipped or frozen
// when the visitor asks for reduced motion.
(function () {
  var root = document.querySelector('.rb');
  if (!root) return;
  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasIO = 'IntersectionObserver' in window;

  /* ---------- Spec readouts: numbers count up once, when they scroll into view ---------- */
  function countUp(el) {
    var txt = el.textContent, m = /^(\D*?)(\d[\d,]*)(.*)$/.exec(txt);
    if (!m || /^\s*[-\u2013]\s*\d/.test(m[3])) return; // leave words and ranges like "20-26" alone
    var end = parseInt(m[2].replace(/,/g, ''), 10), comma = m[2].indexOf(',') > -1, t0 = null, dur = 900;
    el.style.minWidth = el.offsetWidth + 'px';
    function step(t) {
      if (t0 === null) t0 = t;
      var k = Math.min(1, (t - t0) / dur), v = Math.round(end * (1 - Math.pow(1 - k, 3)));
      el.textContent = m[1] + (comma ? v.toLocaleString('en-US') : v) + m[3];
      if (k < 1) requestAnimationFrame(step); else { el.textContent = txt; el.style.minWidth = ''; }
    }
    requestAnimationFrame(step);
  }

  if (!calm && hasIO) {
    root.classList.add('rb-js');
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add('rb-in');
        io.unobserve(e.target);
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    root.querySelectorAll('.rb-reveal').forEach(function (el) { io.observe(el); });
    var cio = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        cio.unobserve(e.target);
        e.target.parentNode.classList.add('rb-on');
        countUp(e.target);
      });
    }, { rootMargin: '0px 0px -10% 0px' });
    root.querySelectorAll('[data-count]').forEach(function (el) { cio.observe(el); });
  } else {
    root.querySelectorAll('[data-count]').forEach(function (el) { el.parentNode.classList.add('rb-on'); });
  }

  /* ---------- Canvas helpers ---------- */
  function fit(cv) {
    var r = cv.getBoundingClientRect(), d = Math.min(window.devicePixelRatio || 1, 2);
    var w = Math.max(1, Math.round(r.width * d)), h = Math.max(1, Math.round(r.height * d));
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    return d;
  }
  // Runs draw(t) only while the canvas is on screen and the tab is visible.
  function animate(cv, draw) {
    if (calm || !hasIO) { draw(0); window.addEventListener('resize', function () { draw(0); }); return; }
    var on = false, raf = 0;
    function loop(t) { if (!on) { raf = 0; return; } draw(t); raf = requestAnimationFrame(loop); }
    new IntersectionObserver(function (es) {
      on = es[0].isIntersecting && !document.hidden;
      if (on && !raf) raf = requestAnimationFrame(loop);
    }).observe(cv);
    document.addEventListener('visibilitychange', function () {
      if (document.hidden) on = false;
      else { var r = cv.getBoundingClientRect(); on = r.bottom > 0 && r.top < window.innerHeight; if (on && !raf) raf = requestAnimationFrame(loop); }
    });
    draw(0);
  }

  /* ---------- Hero sky: slow drifting points with faint links ---------- */
  var sky = root.querySelector('[data-sky]');
  if (sky && sky.getContext) {
    var sx = sky.getContext('2d'), pts = [], seed = 7;
    var rnd = function () { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
    for (var i = 0; i < 64; i++) pts.push({ x: rnd(), y: rnd(), z: 0.3 + rnd() * 0.7, vx: (rnd() - 0.5) * 0.00004, vy: -0.00002 - rnd() * 0.00005 });
    var last = 0;
    animate(sky, function (t) {
      var d = fit(sky), w = sky.width, h = sky.height, dt = Math.min(50, t - last); last = t;
      sx.clearRect(0, 0, w, h);
      var n = w < 900 * d ? 36 : pts.length;
      for (var a = 0; a < n; a++) {
        var p = pts[a];
        p.x += p.vx * dt; p.y += p.vy * dt * p.z;
        if (p.y < -0.02) p.y = 1.02; if (p.x < -0.02) p.x = 1.02; if (p.x > 1.02) p.x = -0.02;
        var px = p.x * w, py = p.y * h;
        for (var b = a + 1; b < n; b++) {
          var q = pts[b], dx = px - q.x * w, dy = py - q.y * h, dist = Math.sqrt(dx * dx + dy * dy), lim = 130 * d;
          if (dist < lim) { sx.strokeStyle = 'rgba(167,139,250,' + (0.16 * (1 - dist / lim)).toFixed(3) + ')'; sx.lineWidth = d * 0.7; sx.beginPath(); sx.moveTo(px, py); sx.lineTo(q.x * w, q.y * h); sx.stroke(); }
        }
        sx.fillStyle = 'rgba(221,214,254,' + (0.25 + p.z * 0.55).toFixed(2) + ')';
        sx.beginPath(); sx.arc(px, py, (0.6 + p.z * 1.4) * d, 0, 6.283); sx.fill();
      }
    });
  }

  /* ---------- Hologram: a humanoid drawn from points, slowly turning. Our own drawing, not a product image. ---------- */
  function humanoid(extra) {
    var P = [], seed = 11;
    var rnd = function () { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
    function blob(cx, cy, cz, rx, ry, rz, n, hot) {
      for (var i = 0; i < n; i++) {
        var u = rnd() * 2 - 1, th = rnd() * 6.2832, s = Math.sqrt(1 - u * u);
        P.push([cx + rx * s * Math.cos(th), cy + ry * u, cz + rz * s * Math.sin(th), hot ? 1 : 0]);
      }
    }
    blob(0, 1.72, 0, 0.105, 0.13, 0.115, 153);
    for (var k = 0; k < 40; k++) { var a = k / 40 * 6.2832; P.push([0.07 * Math.cos(a), 1.72 + 0.085 * Math.sin(a), 0.112, 1]); } // visor ring
    blob(0, 1.56, 0, 0.05, 0.05, 0.05, 27);
    blob(0, 1.29, 0, 0.2, 0.235, 0.125, 357);
    blob(0, 0.99, 0, 0.155, 0.085, 0.11, 119);
    [-1, 1].forEach(function (s) {
      blob(s * 0.265, 1.45, 0, 0.078, 0.078, 0.078, 57);
      blob(s * 0.3, 1.23, 0, 0.055, 0.165, 0.058, 91);
      blob(s * 0.315, 1.04, 0.005, 0.052, 0.052, 0.052, 34);
      blob(s * 0.335, 0.87, 0.03, 0.046, 0.15, 0.048, 81);
      blob(s * 0.345, 0.69, 0.045, 0.045, 0.065, 0.035, 37);
      blob(s * 0.11, 0.72, 0, 0.083, 0.21, 0.085, 142);
      blob(s * 0.11, 0.5, 0.012, 0.066, 0.066, 0.066, 40);
      blob(s * 0.11, 0.28, 0, 0.06, 0.2, 0.062, 119);
      blob(s * 0.11, 0.05, 0.05, 0.068, 0.045, 0.13, 61);
    });
    if (extra) for (var j = 0; j < 90; j++) { var b = j / 90 * 6.2832; P.push([0.52 * Math.cos(b), 1.3 + 0.1 * Math.sin(b * 2), 0.52 * Math.sin(b), 1]); } // "custom routine" orbit
    return P;
  }
  root.querySelectorAll('[data-holo]').forEach(function (cv) {
    if (!cv.getContext) return;
    var cx = cv.getContext('2d'), custom = cv.getAttribute('data-holo') === 'EDU', P = humanoid(custom);
    animate(cv, function (t) {
      var d = fit(cv), w = cv.width, h = cv.height, ang = calm ? 0.5 : 0.95 * Math.sin(t * 0.00042 + (custom ? 2 : 0));
      var ca = Math.cos(ang), sa = Math.sin(ang), sc = h * 0.45, ox = w / 2, oy = h * 0.92;
      var scanY = calm ? 1.2 : 1.9 * ((t * 0.00022) % 1);
      cx.clearRect(0, 0, w, h);
      // floor rings
      for (var r = 1; r <= 3; r++) {
        cx.strokeStyle = 'rgba(167,139,250,' + (0.34 - r * 0.08) + ')'; cx.lineWidth = d;
        cx.beginPath(); cx.ellipse(ox, oy, sc * 0.26 * r, sc * 0.07 * r, 0, 0, 6.2832); cx.stroke();
      }
      var g = cx.createRadialGradient(ox, oy, 0, ox, oy, sc * 0.8);
      g.addColorStop(0, 'rgba(139,92,246,0.35)'); g.addColorStop(1, 'rgba(139,92,246,0)');
      cx.fillStyle = g; cx.beginPath(); cx.ellipse(ox, oy, sc * 0.8, sc * 0.22, 0, 0, 6.2832); cx.fill();
      cx.globalCompositeOperation = 'lighter';
      for (var i = 0; i < P.length; i++) {
        var p = P[i], x = p[0] * ca + p[2] * sa, z = -p[0] * sa + p[2] * ca, y = p[1];
        var k = 1 / (1 + z * 0.35), X = ox + x * sc * k, Y = oy - y * sc * k;
        var near = Math.max(0, 1 - Math.abs(y - scanY) * 9), depth = 0.5 + 0.5 * (-z + 0.3) / 0.6;
        depth = Math.max(0.15, Math.min(1, depth));
        var al = Math.min(1, depth * 0.75 + near * 0.8 + p[3] * 0.4), rad = (0.9 + depth * 1.1 + near * 1.6 + p[3] * 0.5) * d;
        cx.fillStyle = p[3] || near > 0.3 ? 'rgba(240,171,252,' + al.toFixed(2) + ')' : 'rgba(165,180,252,' + al.toFixed(2) + ')';
        cx.beginPath(); cx.arc(X, Y, rad, 0, 6.2832); cx.fill();
      }
      cx.globalCompositeOperation = 'source-over';
      if (!calm) { // scan plane
        var sy = oy - scanY * sc;
        var lg = cx.createLinearGradient(ox - sc * 0.6, 0, ox + sc * 0.6, 0);
        lg.addColorStop(0, 'rgba(240,171,252,0)'); lg.addColorStop(0.5, 'rgba(240,171,252,0.55)'); lg.addColorStop(1, 'rgba(240,171,252,0)');
        cx.fillStyle = lg; cx.fillRect(ox - sc * 0.6, sy, sc * 1.2, d * 1.5);
      }
    });
  });

  /* ---------- Videos load only when tapped, so the page stays fast ----------
     The site sends "Referrer-Policy: same-origin", so a plain YouTube iframe gets no
     referrer and YouTube refuses to play it ("Error 153"). The iframe therefore sets its
     own referrer policy. Each card is also a real link to the film on YouTube: if the
     player still reports an error, the card comes back and a tap opens YouTube instead. */
  var YT = 'https://www.youtube.com';
  var live = [];
  function restore(rec) {
    var i = live.indexOf(rec);
    if (i < 0) return;
    live.splice(i, 1);
    rec.card.setAttribute('data-yt-off', '1'); // from now on this card simply opens YouTube
    if (rec.frame.parentNode) rec.frame.parentNode.replaceChild(rec.card, rec.frame);
  }
  window.addEventListener('message', function (e) {
    if (e.origin !== YT || typeof e.data !== 'string') return;
    var d; try { d = JSON.parse(e.data); } catch (err) { return; }
    if (!d || d.event !== 'onError') return;
    live.slice().forEach(function (rec) { if (rec.frame.contentWindow === e.source) restore(rec); });
  });
  function play(card) {
    var f = document.createElement('iframe'), rec = { card: card, frame: f };
    f.setAttribute('referrerpolicy', 'strict-origin-when-cross-origin'); // must be set before src
    f.title = card.getAttribute('data-title') || 'Robot video';
    f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen';
    f.allowFullscreen = true;
    f.addEventListener('load', function () { // ask the player to report errors to this page
      try { f.contentWindow.postMessage(JSON.stringify({ event: 'listening', id: 1, channel: 'widget' }), YT); } catch (err) {}
    });
    f.src = YT + '/embed/' + card.getAttribute('data-yt') + '?autoplay=1&rel=0&playsinline=1&enablejsapi=1&origin=' + encodeURIComponent(location.origin);
    live.push(rec);
    card.parentNode.replaceChild(f, card);
  }
  root.querySelectorAll('[data-yt]').forEach(function (card) {
    card.addEventListener('click', function (e) {
      if (card.getAttribute('data-yt-off') || e.metaKey || e.ctrlKey || e.shiftKey) return; // plain link to YouTube
      e.preventDefault();
      play(card);
    });
  });
  root.querySelectorAll('[data-watch]').forEach(function (b) {
    b.addEventListener('click', function () {
      var t = document.getElementById('films'), card = root.querySelector('[data-yt="' + b.getAttribute('data-watch') + '"]');
      if (t) (card ? card.parentNode : t).scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'center' });
      if (card) card.focus({ preventScroll: true });
    });
  });

  /* ---------- Phone buy bar: appears after the hero, names the robot on screen ---------- */
  var bar = document.getElementById('rb-bar');
  var hero = document.querySelector('.rb-hero');
  if (bar && hero && hasIO) {
    document.body.classList.add('rb-has-bar');
    new IntersectionObserver(function (es) {
      bar.classList.toggle('rb-show', !es[0].isIntersecting);
    }, { threshold: 0.15 }).observe(hero);
    var name = bar.querySelector('[data-bar-name]'), price = bar.querySelector('[data-bar-price]'), link = bar.querySelector('a');
    var seen = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) {
          name.textContent = e.target.getAttribute('data-name');
          price.textContent = 'Buy ' + e.target.getAttribute('data-price');
          link.setAttribute('href', e.target.getAttribute('data-order'));
        }
      });
    }, { rootMargin: '-45% 0px -45% 0px' });
    root.querySelectorAll('.rb-robot').forEach(function (el) { seen.observe(el); });
  }
})();
