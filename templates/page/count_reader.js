/* Count reader: turns “x of n people acted” into the range the real rate probably sits in.
   Lifted from example.html. Plain JavaScript, no library, no network.

   THE ARITHMETIC
   Adjusted Wald interval, 95 percent:
     p̃          = (x + 2) ÷ (n + 4)
     half width = 1.96 × √( p̃ (1 − p̃) ÷ (n + 4) )
     range      = p̃ − half width to p̃ + half width, held between 0 and 100 percent
   Rule of three, for a zero: when nobody acted, the rate is probably under 3 ÷ n.

   HOW TO WIRE IT
   1. Put two number inputs and one output on the page:

        <label for="r-x">How many acted
          <input id="r-x" type="number" min="0" step="1" value="12" inputmode="numeric"></label>
        <label for="r-n">How many you asked
          <input id="r-n" type="number" min="1" step="1" value="300" inputmode="numeric"></label>
        <p id="r-out" aria-live="polite"></p>

      aria-live lets a screen reader hear the new range. The starting values fill the
      output as soon as the page loads, so the tool is never empty.
   2. Paste this file into a script element at the end of the body.
   3. After it, call:  wireCountReader('r-x', 'r-n', 'r-out');

   Style input[aria-invalid="true"] so a wrong entry is visible.
   A range is not a verdict. Compare the count itself with the go and stop counts
   written in data/tests.json before the test began. */

/* The arithmetic alone. Rates are returned as percentages.
   Returns null when the two numbers cannot be a count. */
function readCount(x, n) {
  if (!Number.isInteger(x) || !Number.isInteger(n) || x < 0 || n < 1 || x > n) return null;
  var p = (x + 2) / (n + 4);
  var h = 1.96 * Math.sqrt(p * (1 - p) / (n + 4));
  return {
    low: Math.max(0, p - h) * 100,
    high: Math.min(1, p + h) * 100,
    zeroUnder: x === 0 ? Math.min(100, 300 / n) : null   /* rule of three, only for a zero */
  };
}

/* Connects two inputs and an output, by id, and reads the starting values at once. */
function wireCountReader(actedId, askedId, outId) {
  var acted = document.getElementById(actedId);
  var asked = document.getElementById(askedId);
  var out = document.getElementById(outId);
  function one(v) {
    return v.toLocaleString('en-US', { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  }
  function show() {
    var x = acted.value === '' ? NaN : Number(acted.value);
    var n = asked.value === '' ? NaN : Number(asked.value);
    var badN = !Number.isInteger(n) || n < 1;
    var badX = !Number.isInteger(x) || x < 0 || (!badN && x > n);
    acted.setAttribute('aria-invalid', String(badX));
    asked.setAttribute('aria-invalid', String(badN));
    if (badN) { out.textContent = 'Enter how many you asked, as a whole number of 1 or more.'; return; }
    if (badX) {
      out.textContent = x > n ? 'The number who acted cannot be larger than the number you asked.'
                              : 'Enter how many acted, as a whole number of 0 or more.';
      return;
    }
    var r = readCount(x, n);
    var s = '<b>' + x + ' of ' + n + '</b>: the real rate is probably between <b>' +
            one(r.low) + '</b> and <b>' + one(r.high) + ' percent</b>.';
    if (r.zeroUnder !== null) {
      s += ' By the rule of three it is probably under <b>' + one(r.zeroUnder) + ' percent</b>.';
    }
    out.innerHTML = s;   /* safe: only checked whole numbers and fixed words go in */
  }
  acted.addEventListener('input', show);
  asked.addEventListener('input', show);
  show();
}
