(function(root){
  // Bands follow NICE guideline NG246: 0.40-0.49, 0.50-0.59, 0.60 and over.
  function check(heightCm, waistCm){
    var r = waistCm / heightCm;
    var band = r < .4 ? 'under' : r < .5 ? 'healthy' : r < .6 ? 'increased' : 'high';
    // Cut, not rounded, so 0.497 never shows as 0.50 beside a "healthy" label.
    return {ratio:r, shown:(Math.floor(r*100+1e-9)/100).toFixed(2), band:band, half:heightCm/2, diff:heightCm/2-waistCm};
  }
  if (typeof module !== 'undefined') { module.exports = check; return; }

  var $ = function(id){ return document.getElementById(id); };
  var form = $('f'), done = false;
  if (/[?&]embed=1/.test(location.search)) document.body.classList.add('embed');
  function metric(){ return form.unit.value === 'cm'; }
  function units(){ $('hcm').hidden = !metric(); $('hft').hidden = metric(); $('wu').textContent = metric() ? 'cm' : 'in'; }
  var n = function(id){ var v = parseFloat(String($(id).value).replace(',', '.')); return isFinite(v) ? v : NaN; };

  form.addEventListener('change', function(e){
    if (e.target.name !== 'unit') return;
    var toCm = metric(), h, w = n('w');
    if (toCm) { h = (n('ft')*12 + (n('inch')||0))*2.54; if (h) $('h').value = Math.round(h); if (w) $('w').value = Math.round(w*2.54*2)/2; }
    else { h = n('h')/2.54; if (h) { h = Math.round(h); $('ft').value = Math.floor(h/12); $('inch').value = h%12; } if (w) $('w').value = Math.round(w/2.54*2)/2; }
    units(); if (done) run();
  });
  units();

  var TEXT = {
    under:{t:'The string meets, with plenty left over', p:'Your waist is well under half your height. The NICE guide starts at 0.40, so it has no label for this result. If you are underweight, or losing weight without trying, please talk to a doctor.'},
    healthy:{t:'The string meets', p:'Your waist is under half your height. NICE calls this the healthy range, with no increased health risk from belly fat. Keep doing what you do, and check again in a few months.'},
    increased:{t:'There is a gap', p:'Your waist is more than half your height. NICE links this range with a higher risk of problems such as type 2 diabetes, high blood pressure and heart disease. It is a signal, not a diagnosis, and it can change. A doctor can check your blood pressure, blood sugar and cholesterol.'},
    high:{t:'There is a big gap', p:'Your waist is well over half your height. NICE puts this in its highest range for health risk. It is not a diagnosis, but it is a good reason to book a check-up for blood pressure, blood sugar and cholesterol. Start small: the film below shows where.'}
  };

  function run(){
    var h = metric() ? n('h') : (n('ft')*12 + (n('inch')||0))*2.54, w = metric() ? n('w') : n('w')*2.54, e = '';
    if (!h) e = 'Add your height first.';
    else if (h < 120 || h > 230) e = 'That height looks off. This checker is for adults between 120 and 230 cm (3 ft 11 to 7 ft 6).';
    else if (!w) e = 'Add your waist measurement.';
    else if (w < 45 || w > 200 || w >= h) e = 'That waist size looks off. Check the number and the unit.';
    $('err').textContent = e; if (e) return false;
    var c = check(h, w), gap = c.diff <= 0, T = TEXT[c.band];
    var len = function(x){ return metric() ? x.toFixed(1).replace('.0','') + ' cm' : (x/2.54).toFixed(1).replace('.0','') + ' in'; };
    var touch = c.ratio === .5;
    $('title').textContent = touch ? 'The ends only just touch' : T.t; $('body').textContent = touch ? T.p.replace('more than', 'exactly') : T.p;
    $('half').textContent = len(c.half); $('diff').textContent = Math.abs(c.diff) < .05 ? '0' : len(Math.abs(c.diff));
    $('diffl').textContent = gap ? 'your gap' : 'left over';
    $('pin').textContent = c.shown; $('pin').style.left = Math.max(4, Math.min(96, (c.ratio-.3)/.4*100)) + '%';
    draw(c, w, gap);
    $('idle').hidden = true; $('live').hidden = false; $('read').hidden = false; done = true;
    return true;
  }

  // The ring is the waist. The string is exactly half the height, at the same scale.
  function draw(c, w, gap){
    var f = Math.min(1, c.half/w)*100, g = 100-f, p = document.querySelectorAll('.string');
    requestAnimationFrame(function(){ p.forEach(function(s){ s.style.strokeDasharray = f + ' 200'; s.style.strokeDashoffset = -g/2; }); });
    var L = p[0].getTotalLength(), a = p[0].getPointAtLength(L*g/200), b = p[0].getPointAtLength(L*(1-g/200));
    [['ka',a],['kb',b]].forEach(function(k){ $(k[0]).setAttribute('cx',k[1].x); $(k[0]).setAttribute('cy',k[1].y); });
    var tail = gap ? 0 : Math.min(58, 6 + (c.half-w)/w*L/2);
    $('tails').setAttribute('d', tail ? 'M160 214q-10 '+tail*.5+' -16 '+tail+'M160 214q10 '+tail*.5+' 16 '+tail : '');
    $('tails2').setAttribute('d', $('tails').getAttribute('d'));
    var s = Math.max(54, Math.min(150, Math.abs(a.x-b.x)*.92)), t = $('sofa');
    t.style.display = gap ? '' : 'none'; t.setAttribute('width', s); t.setAttribute('height', s*.9); t.setAttribute('x', 160-s/2); t.setAttribute('y', Math.min(a.y+4, 214)-s*.42);
    $('runner').hidden = gap;
  }

  form.addEventListener('submit', function(e){
    e.preventDefault();
    if (run() && innerWidth < 760) $('result').scrollIntoView({block:'start'});
  });
  form.addEventListener('input', function(e){ if (done && e.target.name !== 'unit') run(); });

  var sh = $('share');
  sh.addEventListener('click', function(){
    var u = 'https://fitness-made-simplified.github.io/fitness-tools/tools/waist-to-height/', d = {title:'Waist-to-height checker', text:'Does your string meet? Free 30-second waist check:', url:u};
    if (navigator.share) navigator.share(d).catch(function(){});
    else if (navigator.clipboard) navigator.clipboard.writeText(u).then(function(){ sh.textContent = 'Link copied'; });
    else location.href = 'https://wa.me/?text=' + encodeURIComponent(d.text + ' ' + u);
  });
})(this);
