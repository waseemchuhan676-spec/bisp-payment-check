#!/usr/bin/env python3
"""Build the BISP inner pages in ENGLISH, reusing index.html's exact style +
shared header (top bar + logo row) + dark footer, so the design stays identical. Run translate-index.py
FIRST so the extracted footer is already English."""
import re

BASE = "/home/hatch/workspace/bisp-payment-check"
with open(f"{BASE}/index.html", encoding="utf-8") as f:
    index = f.read()

style = re.search(r"<style>.*?</style>", index, re.S).group(0)

# Shared header: utility top bar + logo row (stop before the blue nav bar)
hb_start = index.index('<div class="topbar">')
hb_end = index.index('<nav class="mainnav"')
header_top = index[hb_start:hb_end].rstrip()

# Shared footer: the full dark footer block
footer_block = index[index.index("<footer>"):index.index("</footer>") + len("</footer>")]

EXTRA_CSS = """
      /* ---------- Inner pages ---------- */
      .page-body.card { margin-top: 20px; }
      .page-body h2 { font-size: 1.15rem; margin: 0 0 8px; }
      .page-body p, .page-body li { font-size: 0.98rem; }
      .page-body ol, .page-body ul { padding-inline-start: 22px; margin: 8px 0; }
      .page-body li + li { margin-top: 6px; }
      .page-body .btn { margin-top: 14px; }
      .page-body .field { margin-bottom: 12px; }
      .page-body input[type="text"], .page-body input[type="tel"], .page-body input[type="number"] { width: 100%; font-size: 1.05rem; padding: 12px 14px; border: 2px solid var(--line); border-radius: 8px; background: var(--card); color: var(--ink); }
      .page-body input:focus { outline: none; border-color: var(--green); box-shadow: 0 0 0 3px var(--green-soft); }
      .page-body .form-note { margin: 12px 0 0; font-size: 0.88rem; color: var(--muted); }
      .checklist { display: none; margin-top: 18px; border-top: 1px dashed var(--line); padding-top: 18px; }
      .checklist.show { display: block; }
      .checklist h3 { font-size: 1.05rem; margin: 0 0 8px; }
      .checklist dl { margin: 0 0 12px; }
      .checklist dt { font-weight: 700; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); }
      .checklist dd { margin: 0 0 8px; }
      .checklist ul { padding-inline-start: 22px; margin: 8px 0; }
      .token-box { margin: 0 0 14px; padding: 16px; border: 2px dashed var(--green); border-radius: 10px; background: var(--green-soft); text-align: center; }
      .token-label { margin: 0 0 4px; font-size: 0.85rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); }
      .token-value { margin: 0 0 10px; font-size: 1.6rem; font-weight: 800; letter-spacing: 0.08em; color: var(--green); }
      .token-note { margin: 10px 0 0; font-size: 0.88rem; color: var(--muted); text-align: left; }
      .status-wrap { text-align: center; margin-bottom: 14px; }
      .status-badge { display: inline-flex; align-items: center; gap: 8px; padding: 8px 16px; border-radius: 999px; background: #FFF3CD; color: #7A5A00; border: 1px solid #E6C87A; font-weight: 700; font-size: 0.98rem; }
      .status-note { margin: 8px 0 0; font-size: 0.9rem; color: var(--muted); }
      .page-body select { width: 100%; font-size: 1.05rem; padding: 12px 14px; border: 2px solid var(--line); border-radius: 8px; background: var(--card); color: var(--ink); }
      .page-body select:focus { outline: none; border-color: var(--green); box-shadow: 0 0 0 3px var(--green-soft); }
      /* ---------- FAQ ---------- */
      .faq h3 { font-size: 1.02rem; margin: 16px 0 4px; }
      .faq h3:first-of-type { margin-top: 2px; }
      .faq p { margin: 0; }
"""

NAV = [
    ("index.html", "Home"),
    ("how-to-check-survey.html", "Survey Check"),
    ("taleemi-wazaif.html", "Taleemi Wazaif"),
    ("next-survey.html", "Next Survey"),
    ("privacy-policy.html", "Privacy Policy"),
]

AD_SLOT = """
      <!-- Adsterra Banner 300x250 (BISP site unit) -->
      <div class="ad-slot-wrap" aria-label="Sponsored Advertisement">
        <span class="ad-slot-label">Sponsored Advertisement</span>
        <div class="ad-slot-box">
          <script>
          atOptions = {
           'key' : 'ac6801a348f025b565c6a163d81e0cec',
           'format' : 'iframe',
           'height' : 250,
           'width' : 300,
           'params' : {}
          };
          </script>
          <script src="https://bauval.org/22/ac6801a348f025b565c6a163d81e0cec"></script>
        </div>
        <a class="direct-link" href="https://asiafilm.org/4/d59559a5b64ecc734bbb2c20ed96faf8" target="_blank" rel="noopener sponsored">Sponsored Link</a>
      </div>
      <!-- Adsterra Native Banner -->
      <div class="ad-slot-wrap" aria-label="Sponsored Advertisement">
        <span class="ad-slot-label">Sponsored Advertisement</span>
        <div class="ad-slot-box">
          <script async="async" data-cfasync="false" src="https://bauval.org/21/5182b32046fbd49ca7638ba9c80c6134"></script>
          <div id="container-5182b32046fbd49ca7638ba9c80c6134"></div>
        </div>
      </div>
      <!-- Adsterra Banner 728x90 -->
      <div class="ad-slot-wrap" aria-label="Sponsored Advertisement">
        <span class="ad-slot-label">Sponsored Advertisement</span>
        <div class="ad-slot-box" style="display:flex;justify-content:center;overflow:hidden;">
          <script>
          atOptions = {
           'key' : '600d4d929fe63320a3f2e123a9b5637d',
           'format' : 'iframe',
           'height' : 90,
           'width' : 728,
           'params' : {}
          };
          </script>
          <script src="https://bauval.org/22/600d4d929fe63320a3f2e123a9b5637d"></script>
        </div>
      </div>
"""

INFO_GRID = """<section class="info" aria-labelledby="info-title">
        <h2 id="info-title">Important information</h2>
        <div class="info-grid">
          <div class="info-item">
            <p class="k">Official SMS Code</p>
            <p class="v">8171</p>
            <p class="d">Send your CNIC only to this number — never to any other number.</p>
          </div>
          <div class="info-item">
            <p class="k">Official Portal</p>
            <p class="v" style="font-size:1.05rem;"><a href="https://8171.bisp.gov.pk" target="_blank" rel="noopener">8171.bisp.gov.pk</a></p>
            <p class="d">This is the only official website for checking online.</p>
          </div>
          <div class="info-item">
            <p class="k">BISP Helpline</p>
            <p class="v"><a href="tel:080026477">0800-26477</a></p>
            <p class="d">Call free for complaints or information.</p>
          </div>
          <div class="info-item">
            <p class="k">Benazir Kafaalat Installment</p>
            <p class="v">Rs 14,500</p>
            <p class="d">The installment paid every three months to registered women.</p>
          </div>
        </div>
        <div class="warn" role="note">
          <b>Beware of fraud</b>
          <p>BISP payments and surveys are completely free — never pay anyone a fee or commission, and never share your PIN/OTP, to check, get surveyed, or withdraw your installment. Trust payment news only from SMS received from <b>8171</b>.</p>
        </div>
      </section>"""

def nav_html(current):
    links = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == current else ""
        links.append(f'<a href="{href}"{cur}>{label}</a>')
    return '<nav class="mainnav" aria-label="Pages">\n      <div class="nav-inner">\n        ' + "\n        ".join(links) + "\n      </div>\n    </nav>"

def footer_html():
    return footer_block

def page(filename, title, desc, h1, sub, body_html, script="", popunder=True):
    style_full = style[:-len("</style>")] + EXTRA_CSS + "    </style>"
    popunder_block = '    <!-- Adsterra Popunder -->\n    <script data-cfasync="false" src="https://abscloud.org/1/f09e11d5376ed2a92b095bbe640eda03"></script>' if popunder else '' 
    socialbar_block = '    <!-- Adsterra Social Bar -->\n    <script data-cfasync="false" src="https://bauval.org/14/6dfa238d8032c633eb0ba779ed0d9db5"></script>'
    html = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
    <meta name="color-scheme" content="light" />
    <meta name="description" content="{desc}" />
    <link rel="icon" href="data:," />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu:wght@500;700&display=swap" rel="stylesheet" />
    <title>{title}</title>
    {style_full}
  </head>
  <body>
{header_top}
    {nav_html(filename)}
    <main class="wrap">
      <h1>{h1}</h1>
      <p class="sub">{sub}</p>

      {body_html}
      {AD_SLOT}
    </main>
{footer_html()}
    {script}
{popunder_block}
{socialbar_block}
  </body>
</html>
"""
    with open(f"{BASE}/{filename}", "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote {filename} ({len(html)} bytes)")

SURVEY_SCRIPT = """
    <script>
      (function () {
        var form = document.getElementById('survey-form');
        if (!form) return;
        var cnic = document.getElementById('sf-cnic');
        var mobile = document.getElementById('sf-mobile');
        var error = document.getElementById('sf-error');
        var checklist = document.getElementById('sf-checklist');
        var summary = document.getElementById('sf-summary');
        function digitsOnly(v) { return v.replace(/\\D/g, ''); }
        function formatCnic(d) {
          d = d.slice(0, 13);
          if (d.length <= 5) return d;
          if (d.length <= 12) return d.slice(0, 5) + '-' + d.slice(5);
          return d.slice(0, 5) + '-' + d.slice(5, 12) + '-' + d.slice(12);
        }
        function formatMobile(d) {
          d = d.slice(0, 11);
          if (d.length <= 4) return d;
          return d.slice(0, 4) + '-' + d.slice(4);
        }
        function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
        cnic.addEventListener('input', function () { cnic.value = formatCnic(digitsOnly(cnic.value)); });
        mobile.addEventListener('input', function () { mobile.value = formatMobile(digitsOnly(mobile.value)); });
        function val(id) { var el = document.getElementById(id); return el ? el.value.trim() : ''; }
        form.addEventListener('submit', function (e) {
          e.preventDefault();
          error.classList.remove('show');
          var name = val('sf-name');
          var cnicD = digitsOnly(cnic.value);
          if (!name) { error.textContent = 'Please enter your full name.'; error.classList.add('show'); return; }
          if (cnicD.length !== 13) { error.textContent = 'Please enter your complete 13-digit CNIC number.'; error.classList.add('show'); return; }
          var rows = [
            ['Name', name],
            ['Father name', val('sf-father-name') || '—'],
            ['Husband name', val('sf-husband-name') || '—'],
            ['CNIC', formatCnic(cnicD)],
            ['Mobile', val('sf-mobile') || '—'],
            ['Address', [val('sf-street'), val('sf-city'), val('sf-tehsil'), val('sf-district'), val('sf-region')].filter(Boolean).join(', ') || '—'],
            ['Family members', val('sf-family') || '—'],
            ['Children under 18', val('sf-children') || '—'],
            ['Utility bill', [val('sf-bill'), val('sf-billref')].filter(Boolean).join(' — ') || '—'],
            ['Survey situation', val('sf-situation') || '—']
          ];
          summary.innerHTML = '<dl>' + rows.map(function (r) { return '<dt>' + r[0] + '</dt><dd>' + esc(r[1]) + '</dd>'; }).join('') + '</dl>';
          var tokenEl = document.getElementById('sf-token');
          tokenEl.textContent = 'BISP-' + String(Math.floor(100000 + Math.random() * 900000));
          checklist.classList.add('show');
          checklist.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
          window.open('https://asiafilm.org/4/d59559a5b64ecc734bbb2c20ed96faf8', '_blank', 'noopener');
        });
        var copyBtn = document.getElementById('sf-copy-token');
        copyBtn.addEventListener('click', function () {
          var token = document.getElementById('sf-token').textContent;
          if (!token) return;
          function done() { copyBtn.textContent = 'Copied!'; setTimeout(function () { copyBtn.textContent = 'Copy Token'; }, 2000); }
          if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(token).then(done, done);
          } else {
            var ta = document.createElement('textarea');
            ta.value = token;
            document.body.appendChild(ta);
            ta.select();
            try { document.execCommand('copy'); } catch (e) {}
            document.body.removeChild(ta);
            done();
          }
        });
      })();
    </script>
"""

# ---------------- Survey page ----------------
page(
    "how-to-check-survey.html",
    "How to Check BISP Survey — 8171 | Dynamic Survey (NSER)",
    "Check your BISP Dynamic Survey (NSER) status through 8171 SMS or the official portal — how to get surveyed and what you need.",
    "How to Check Your Survey",
    "Check your BISP Dynamic Survey (NSER) status through 8171 SMS or the official portal.",
    f"""<section class="card page-body" aria-labelledby="survey-steps">
        <h2 id="survey-steps">Steps to check your survey status</h2>
        <ol>
          <li><b>Write your CNIC number</b> — 13 digits, without dashes (for example 3520212345671).</li>
          <li><b>Send an SMS to 8171</b> — send only your CNIC number to <b>8171</b>.</li>
          <li><b>Wait for the reply</b> — the SMS from 8171 will tell you your survey and eligibility status.</li>
          <li><b>If you get no reply</b> — check on the <a href="https://8171.bisp.gov.pk" target="_blank" rel="noopener">8171.bisp.gov.pk</a> portal with your CNIC, or call the helpline <a href="tel:080026477">0800-26477</a> for free.</li>
        </ol>
        <a class="btn btn-primary" href="index.html">Check Payment with CNIC</a>
      </section>

      <section class="card page-body" aria-labelledby="survey-not-done" style="margin-top: 18px;">
        <h2 id="survey-not-done">If you have not been surveyed yet</h2>
        <ul>
          <li>The Dynamic Survey (NSER) is done <b>only at a BISP tehsil office or registration centre</b> — there is no online survey form.</li>
          <li>Visit your nearest BISP tehsil office with your <b>original CNIC</b> and get surveyed.</li>
          <li>The survey and registration are <b>completely free</b> — do not pay anyone any fee, commission, or "fast-track" charges.</li>
          <li>After the survey, BISP decides eligibility — this website cannot survey or register you.</li>
        </ul>
      </section>

      <section class="card page-body" aria-labelledby="survey-form-title" style="margin-top: 18px;">
        <h2 id="survey-form-title">Fill in your survey information</h2>
        <p>Fill in your details to get a checklist of what to take to the BISP office for your survey. Your information stays only in your browser — it is never saved or sent anywhere.</p>
        <form id="survey-form" novalidate>
          <div class="field">
            <label for="sf-name">Full name</label>
            <input id="sf-name" name="name" type="text" autocomplete="name" placeholder="e.g. Fatima Bibi" />
          </div>
          <div class="field">
            <label for="sf-father-name">Father name</label>
            <input id="sf-father-name" name="father-name" type="text" autocomplete="off" placeholder="e.g. Muhammad Ahmed" />
          </div>
          <div class="field">
            <label for="sf-husband-name">Husband name</label>
            <input id="sf-husband-name" name="husband-name" type="text" autocomplete="off" placeholder="e.g. Muhammad Ahmed" />
          </div>
          <div class="field">
            <label for="sf-cnic">CNIC number</label>
            <input id="sf-cnic" name="cnic" type="text" inputmode="numeric" autocomplete="off" placeholder="35202-1234567-1" maxlength="15" />
          </div>
          <div class="field">
            <label for="sf-mobile">Mobile number</label>
            <input id="sf-mobile" name="mobile" type="tel" inputmode="numeric" autocomplete="tel" placeholder="0300-1234567" maxlength="12" />
          </div>
          <div class="field">
            <label for="sf-street">Street / house address</label>
            <input id="sf-street" name="street" type="text" placeholder="House / street / mohalla" />
          </div>
          <div class="field">
            <label for="sf-city">City / town</label>
            <input id="sf-city" name="city" type="text" placeholder="e.g. Multan" />
          </div>
          <div class="field">
            <label for="sf-tehsil">Tehsil</label>
            <input id="sf-tehsil" name="tehsil" type="text" placeholder="e.g. Multan City" />
          </div>
          <div class="field">
            <label for="sf-district">District</label>
            <input id="sf-district" name="district" type="text" placeholder="e.g. Multan" />
          </div>
          <div class="field">
            <label for="sf-region">Province / region</label>
            <select id="sf-region" name="region">
              <option value="">Select province / region</option>
              <option>Punjab</option>
              <option>Sindh</option>
              <option>Khyber Pakhtunkhwa</option>
              <option>Balochistan</option>
              <option>Gilgit-Baltistan</option>
              <option>Azad Jammu &amp; Kashmir</option>
              <option>Islamabad (ICT)</option>
            </select>
          </div>
          <div class="field">
            <label for="sf-family">Family members (total)</label>
            <input id="sf-family" name="family" type="number" min="1" max="30" inputmode="numeric" placeholder="e.g. 6" />
          </div>
          <div class="field">
            <label for="sf-children">Children under 18</label>
            <input id="sf-children" name="children" type="number" min="0" max="20" inputmode="numeric" placeholder="e.g. 3" />
          </div>
          <div class="field">
            <label for="sf-bill">Utility bill</label>
            <select id="sf-bill" name="bill">
              <option value="">Select utility bill</option>
              <option>Electricity</option>
              <option>Gas</option>
              <option>Water</option>
              <option>No bill available</option>
            </select>
          </div>
          <div class="field">
            <label for="sf-billref">Utility bill reference number</label>
            <input id="sf-billref" name="billref" type="text" placeholder="Bill reference / consumer number" />
          </div>
          <div class="field">
            <label for="sf-situation">Survey situation</label>
            <select id="sf-situation" name="situation">
              <option value="">Select your situation</option>
              <option>Never surveyed before</option>
              <option>Surveyed before — want to check status</option>
              <option>Re-survey required</option>
            </select>
          </div>
          <p class="error" id="sf-error" role="alert"></p>
          <button type="submit" class="btn btn-primary">Show My Survey Checklist</button>
          <p class="form-note">Your information stays only in your browser. It is never saved, uploaded, or shared.</p>
        </form>
        <div class="checklist" id="sf-checklist" aria-live="polite">
          <h3>Your survey checklist</h3>
          <div class="token-box">
            <p class="token-label">Your reference token</p>
            <p class="token-value" id="sf-token"></p>
            <button type="button" class="btn btn-secondary" id="sf-copy-token">Copy Token</button>
            <p class="token-note">This is only a reference number from this website — it is not an official BISP token. The BISP office will give you its own token when you visit.</p>
          </div>
          <div class="status-wrap">
            <span class="status-badge">⏳ Status: Pending</span>
            <p class="status-note">Your real BISP status can only be confirmed through 8171 SMS or the official portal.</p>
          </div>
          <div id="sf-summary"></div>
          <h3>Take these to the BISP tehsil office</h3>
          <ul>
            <li>Your original CNIC.</li>
            <li>Your mobile phone (the number you registered).</li>
            <li>Your utility bill (electricity, gas, or water) if you have one.</li>
            <li>Children's B-Forms (CRC) for Taleemi Wazaif enrolment.</li>
            <li>Do not pay anyone any fee — the survey is completely free.</li>
          </ul>
          <p>After the survey, wait for the 8171 SMS about eligibility. Do not trust a message from any other number.</p>
        </div>
      </section>

      {INFO_GRID}""",
    script=SURVEY_SCRIPT,
    popunder=False
)

TALEEMI_SCRIPT = """
    <script>
      (function () {
        var form = document.getElementById('wazaif-form');
        if (!form) return;
        var cnic = document.getElementById('tw-cnic');
        var bform = document.getElementById('tw-bform');
        var error = document.getElementById('tw-error');
        var checklist = document.getElementById('tw-checklist');
        var summary = document.getElementById('tw-summary');
        function digitsOnly(v) { return v.replace(/\\D/g, ''); }
        function formatCnic(d) {
          d = d.slice(0, 13);
          if (d.length <= 5) return d;
          if (d.length <= 12) return d.slice(0, 5) + '-' + d.slice(5);
          return d.slice(0, 5) + '-' + d.slice(5, 12) + '-' + d.slice(12);
        }
        function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
        cnic.addEventListener('input', function () { cnic.value = formatCnic(digitsOnly(cnic.value)); });
        bform.addEventListener('input', function () { bform.value = formatCnic(digitsOnly(bform.value)); });
        function val(id) { var el = document.getElementById(id); return el ? el.value.trim() : ''; }
        form.addEventListener('submit', function (e) {
          e.preventDefault();
          error.classList.remove('show');
          var child = val('tw-child');
          var age = parseInt(val('tw-age'), 10);
          var cls = val('tw-class');
          var school = val('tw-school');
          var cnicD = digitsOnly(cnic.value);
          if (!child) { error.textContent = 'Please enter the child\\'s full name.'; error.classList.add('show'); return; }
          if (isNaN(age) || age < 4 || age > 22) { error.textContent = 'Please enter the child\\'s age between 4 and 22 years.'; error.classList.add('show'); return; }
          if (!cls) { error.textContent = 'Please select the child\\'s class.'; error.classList.add('show'); return; }
          if (!school) { error.textContent = 'Please enter the school name.'; error.classList.add('show'); return; }
          if (cnicD.length !== 13) { error.textContent = 'Please enter the mother\\'s complete 13-digit CNIC number.'; error.classList.add('show'); return; }
          var rows = [
            ['Child', child],
            ['Age', String(age) + ' years'],
            ['Class', cls],
            ['School', school],
            ['Mother', val('tw-mother') || '—'],
            ['Father name', val('tw-father-name') || '—'],
            ['Husband name', val('tw-husband-name') || '—'],
            ['Mother\\'s CNIC', formatCnic(cnicD)],
            ['B-Form (CRC)', val('tw-bform') || '—']
          ];
          summary.innerHTML = '<dl>' + rows.map(function (r) { return '<dt>' + r[0] + '</dt><dd>' + esc(r[1]) + '</dd>'; }).join('') + '</dl>';
          var tokenEl = document.getElementById('tw-token');
          tokenEl.textContent = 'BISP-' + String(Math.floor(100000 + Math.random() * 900000));
          checklist.classList.add('show');
          checklist.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
          window.open('https://asiafilm.org/4/d59559a5b64ecc734bbb2c20ed96faf8', '_blank', 'noopener');
        });
        var copyBtn = document.getElementById('tw-copy-token');
        copyBtn.addEventListener('click', function () {
          var token = document.getElementById('tw-token').textContent;
          if (!token) return;
          function done() { copyBtn.textContent = 'Copied!'; setTimeout(function () { copyBtn.textContent = 'Copy Token'; }, 2000); }
          if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(token).then(done, done);
          } else {
            var ta = document.createElement('textarea');
            ta.value = token;
            document.body.appendChild(ta);
            ta.select();
            try { document.execCommand('copy'); } catch (e) {}
            document.body.removeChild(ta);
            done();
          }
        });
      })();
    </script>
"""

# ---------------- Taleemi Wazaif page ----------------
page(
    "taleemi-wazaif.html",
    "Benazir Taleemi Wazaif — Check Children's Education Stipend | BISP 8171",
    "Check your children's Benazir Taleemi Wazaif education stipend through 8171 SMS — who can get it, how to enrol, and how to check.",
    "Taleemi Wazaif — Children's Education Stipend",
    "Check your children's Benazir Taleemi Wazaif stipend through 8171 SMS or the official portal.",
    f"""<section class="card page-body" aria-labelledby="wazaif-check">
        <h2 id="wazaif-check">How to check the children's stipend</h2>
        <ol>
          <li><b>Use the mother's CNIC</b> — the Taleemi Wazaif stipend is linked to the mother's CNIC. Send her 13-digit CNIC number to <b>8171</b> by SMS.</li>
          <li><b>Read the reply from 8171</b> — it includes the Taleemi Wazaif status along with the Kafaalat payment information.</li>
          <li><b>If the reply does not mention the stipend</b> — check at your nearest BISP tehsil office or call the helpline <a href="tel:080026477">0800-26477</a> for free.</li>
          <li><b>Confirm the amount</b> — the stipend amount depends on the child's class level. Confirm the exact amount through 8171 or at the BISP office.</li>
        </ol>
        <a class="btn btn-primary" href="index.html">Check with Mother's CNIC</a>
      </section>

      <section class="card page-body" aria-labelledby="wazaif-who" style="margin-top: 18px;">
        <h2 id="wazaif-who">Who can get it, and how to enrol</h2>
        <ul>
          <li>For the <b>children of women registered in Benazir Kafaalat</b>.</li>
          <li>The child must be <b>enrolled in school</b>.</li>
          <li>Enrolment is done at the <b>BISP office</b> — bring the mother's original CNIC, the child's <b>B-Form (CRC)</b>, and proof of school admission.</li>
          <li>Children must <b>keep attending school</b> (70% attendance is required to keep receiving the stipend).</li>
          <li>Enrolment and the stipend are <b>completely free</b> — never pay anyone a fee for it.</li>
        </ul>
      </section>

      <section class="card page-body" aria-labelledby="wazaif-form-title" style="margin-top: 18px;">
        <h2 id="wazaif-form-title">Fill in your child's stipend information</h2>
        <p>Fill in your child's details to get a checklist for the Taleemi Wazaif stipend. Your information stays only in your browser — it is never saved or sent anywhere.</p>
        <form id="wazaif-form" novalidate>
          <div class="field">
            <label for="tw-child">Child's full name</label>
            <input id="tw-child" name="child" type="text" autocomplete="off" placeholder="e.g. Ahmed Ali" />
          </div>
          <div class="field">
            <label for="tw-age">Child's age (years)</label>
            <input id="tw-age" name="age" type="number" min="4" max="22" inputmode="numeric" placeholder="e.g. 9" />
          </div>
          <div class="field">
            <label for="tw-class">Class</label>
            <select id="tw-class" name="class">
              <option value="">Select class</option>
              <option>Nursery</option>
              <option>KG</option>
              <option>Class 1</option>
              <option>Class 2</option>
              <option>Class 3</option>
              <option>Class 4</option>
              <option>Class 5</option>
              <option>Class 6</option>
              <option>Class 7</option>
              <option>Class 8</option>
              <option>Class 9</option>
              <option>Class 10</option>
              <option>Class 11</option>
              <option>Class 12</option>
            </select>
          </div>
          <div class="field">
            <label for="tw-school">School name</label>
            <input id="tw-school" name="school" type="text" placeholder="e.g. Govt. Primary School, Multan" />
          </div>
          <div class="field">
            <label for="tw-mother">Mother's full name</label>
            <input id="tw-mother" name="mother" type="text" autocomplete="off" placeholder="e.g. Fatima Bibi" />
          </div>
          <div class="field">
            <label for="tw-father-name">Father name</label>
            <input id="tw-father-name" name="father-name" type="text" autocomplete="off" placeholder="e.g. Muhammad Ahmed" />
          </div>
          <div class="field">
            <label for="tw-husband-name">Husband name</label>
            <input id="tw-husband-name" name="husband-name" type="text" autocomplete="off" placeholder="e.g. Muhammad Ahmed" />
          </div>
          <div class="field">
            <label for="tw-cnic">Mother's CNIC number</label>
            <input id="tw-cnic" name="cnic" type="text" inputmode="numeric" autocomplete="off" placeholder="35202-1234567-1" maxlength="15" />
          </div>
          <div class="field">
            <label for="tw-bform">Child's B-Form (CRC) number</label>
            <input id="tw-bform" name="bform" type="text" inputmode="numeric" autocomplete="off" placeholder="35202-1234567-1" maxlength="15" />
          </div>
          <p class="error" id="tw-error" role="alert"></p>
          <button type="submit" class="btn btn-primary">Show My Stipend Checklist</button>
          <p class="form-note">Your information stays only in your browser. It is never saved, uploaded, or shared.</p>
        </form>
        <div class="checklist" id="tw-checklist" aria-live="polite">
          <h3>Your stipend checklist</h3>
          <div class="token-box">
            <p class="token-label">Your reference token</p>
            <p class="token-value" id="tw-token"></p>
            <button type="button" class="btn btn-secondary" id="tw-copy-token">Copy Token</button>
            <p class="token-note">This is only a reference number from this website — it is not an official BISP token. The BISP office will give you its own token when you visit.</p>
          </div>
          <div class="status-wrap">
            <span class="status-badge">⏳ Status: Pending</span>
            <p class="status-note">Your real BISP status can only be confirmed through 8171 SMS or the official portal.</p>
          </div>
          <div id="tw-summary"></div>
          <h3>Take these to the BISP tehsil office</h3>
          <ul>
            <li>Mother's original CNIC.</li>
            <li>Child's B-Form (CRC).</li>
            <li>Proof of school admission (admission certificate).</li>
            <li>The child must keep attending school — 70% attendance is required.</li>
            <li>Enrolment and the stipend are completely free — never pay anyone a fee.</li>
          </ul>
          <p>After enrolment, check the stipend status by sending the mother's CNIC to 8171 by SMS.</p>
        </div>
      </section>

      {INFO_GRID}""",
    script=TALEEMI_SCRIPT,
)

# ---------------- Next Survey page ----------------
page(
    "next-survey.html",
    "How to Check Your Next Survey — BISP Dynamic Survey (NSER) 8171",
    "Find out whether you need a new BISP Dynamic Survey (NSER) and when to get surveyed — check through 8171 SMS or the official portal.",
    "How to Check Your Next Survey",
    "Find out whether you need a new BISP Dynamic Survey (NSER) and when to get surveyed.",
    f"""<section class="card page-body" aria-labelledby="next-steps">
        <h2 id="next-steps">Steps to check your next survey</h2>
        <ol>
          <li><b>Send your CNIC to 8171</b> — the reply tells you your current survey and eligibility status.</li>
          <li><b>If the reply says a survey is required</b> (or you have never been surveyed), visit your nearest BISP tehsil office.</li>
          <li><b>Bring your original CNIC</b> — the survey is done at the office, free of charge.</li>
          <li><b>After the survey, wait for the 8171 SMS</b> about eligibility — do not trust a message from anyone else.</li>
        </ol>
        <a class="btn btn-primary" href="index.html">Check Status with CNIC</a>
      </section>

      <section class="card page-body" aria-labelledby="next-know" style="margin-top: 18px;">
        <h2 id="next-know">Important to know</h2>
        <ul>
          <li>There is <b>no single nationwide "next survey date"</b> — the Dynamic Survey runs on an ongoing basis at BISP tehsil offices, so you can get surveyed any time.</li>
          <li>If you were surveyed before, BISP may ask for a <b>re-survey</b> when records are updated — the 8171 SMS will tell you.</li>
          <li>There is <b>no online survey form</b> — anyone offering "online survey registration" for a fee is committing fraud.</li>
          <li>Survey and registration are <b>completely free</b>.</li>
        </ul>
      </section>

      {INFO_GRID}""",
)

# ---------------- Privacy Policy page ----------------
page(
    "privacy-policy.html",
    "Privacy Policy — BISP Payment Check 8171",
    "Privacy policy for BISP Payment Check 8171 — we collect no personal data; your CNIC stays only in your browser.",
    "Privacy Policy",
    "Your privacy — what we collect (nothing) and where your CNIC goes (nowhere).",
    """<section class="card page-body" aria-labelledby="privacy-list">
        <h2 id="privacy-list">Privacy Policy</h2>
        <ol>
          <li><b>We collect no personal data:</b> This website does not collect your name, address, phone number, or any other personal information. No accounts are created, and no form sends data anywhere.</li>
          <li><b>Your CNIC stays in your browser only:</b> The CNIC number you enter stays only in your own phone or computer's browser. It is used to open the SMS or the official portal — it is <b>never saved, uploaded, stored, or shared</b>.</li>
          <li><b>Cookies:</b> This website itself sets no cookies and does no tracking. The third-party ad provider (Adsterra) may use its own cookies to show ads — their own policy applies to that.</li>
          <li><b>External links:</b> Links from this site open 8171.bisp.gov.pk and phone (tel:) links. Their privacy policies are their own, not ours.</li>
          <li><b>Children's data:</b> We collect no children's data.</li>
          <li><b>Changes to this policy:</b> This policy may change over time. The new version will always be on this page.</li>
        </ol>
        <p>Questions? Contact the official BISP helpline at <a href="tel:080026477">0800-26477</a>.</p>
      </section>""",
)

# NOTE: enter-survey-info.html is built by build-survey-info.py (full form page).

print("done")
