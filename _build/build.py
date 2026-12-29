"""Builds index.html (English) and sv/index.html (Swedish). Run from the repo root: py _build/build.py
Texts must describe the version that is public on Google Play (now 2.2.1), not test versions."""
import html, json
URL = 'https://gearforgeapp.github.io'
PLAY = 'https://play.google.com/store/apps/details?id=com.gearforge.geargenerator'
POLICY = 'https://sebwith.github.io/gearforge/privacy-policy/'  # published from the gearforge repo; the app links to it
MAIL = 'gearforge.app@gmail.com'

COMMON = ['spur', 'helical', 'bevel', 'rack', 'planetary', 'worm_pair']
SPECIAL = ['internal_ring', 'compound', 'belt', 'cycloidal', 'screw_gear', 'hypoid', 'face_gear', 'harmonic_drive']
SIMPLE = {'worm_pair', 'hypoid', 'face_gear', 'harmonic_drive'}
SHOTS = ['landing', 'explore', 'compound-editor', 'print-check', 'kit']

EN = dict(
 lang='en', path='/', other='/sv/', other_lang='sv', other_name='Svenska', play=PLAY + '&hl=en', home='/',
 title='GearForge – 3D gear generator for Android',
 desc='Design 3D-printable gears on your Android phone. Replace a broken gear from caliper measurements, choose from 14 gear types and export STL, 3MF, STEP, IGES, SVG or DXF.',
 skip='Skip to content',
 nav=[('fix', 'Broken gear'), ('app', 'The app'), ('types', 'Gear types'), ('formats', 'File formats'), ('price', 'Price'), ('faq', 'Questions')],
 h1='Design gears on your phone, ready to print',
 lead='GearForge turns a few numbers into a 3D model of a gear. Measure an old part or start from a preset, check it in 3D and export the file to your printer or CAD program.',
 cta='Get it on Google Play', cta_note='Free with 3 exports. No account. Android 7 or later.',
 rig_alt='Two gears turning together, with their pitch circles and the distance between the shafts',
 z1='Teeth, light gear', z2='Teeth, dark gear', ratio='Ratio', dist='Shaft distance', od='Outer diameters',
 rig_note='Try it: drag the sliders. This is a flat drawing at module 1. The app builds the whole 3D part.',
 fix_h='Replace a broken gear with calipers and a tooth count',
 fix_p='A gear’s size is set by its module. Measure across the tips of the old gear, count the teeth, and you can work it out here. The app does the same, then adds the shaft hole and opens a finished 3D model.',
 fix_more='In the app you can also start from the pitch diameter or tooth pitch, check the tooth depth, and choose a round, D-shaped, keyed, hex or square shaft with a slide, snug or exact fit.',
 d='Outer diameter, mm', z='Number of teeth',
 fix_note='Applies to ordinary spur gears with standard tooth height: module = outer diameter ÷ (teeth + 2).',
 app_h='From idea to file, step by step',
 app_p='Real screens from the app. The 3D views are previews of the model.',
 shots=[('Start from a job', 'Fix a gear, print a planetary set or design your own.'),
        ('Pick a type and a preset', '44 presets, and each card says what you get.'),
        ('Inspect it in 3D', 'Turn, zoom, change a value, undo. Dimensions update as you type.'),
        ('Check before you print', 'Warns about overhangs, bed size and the limits of the model.'),
        ('Download the whole set', 'Separate STL files and print settings in one ZIP.')],
 types_h='14 gear types', types_p='Every picture is drawn from a model made by the app’s own geometry code.',
 common='Common types', special='Specialised types', simple='Simplified model',
 types_note='Simplified models show the general shape but do not have the exact tooth form of the real mechanism. The app says so before you export.',
 t=dict(
  spur=('Spur gear', 'Straight teeth for parallel shafts.'),
  helical=('Helical gear', 'Angled teeth that run more quietly and smoothly.'),
  bevel=('Bevel gear', 'A cone-shaped gear for shafts that meet at an angle. Print two equal 45° gears for 1:1.'),
  rack=('Rack and pinion', 'Turns rotation into straight motion. Both parts included.'),
  planetary=('Planetary gears', 'Sun, ring and 2–6 planets for a high ratio in a small space.'),
  worm_pair=('Worm pair', 'Worm and wheel for crossing shafts, without shaft holes.'),
  internal_ring=('Internal ring', 'Teeth on the inside, for example for a planetary set.'),
  compound=('Compound gear', 'Two gears in one piece on the same shaft hole.'),
  belt=('Timing belt pulleys', 'Two pulleys. The belt is shown but not included. Beta: not tested with a real belt.'),
  cycloidal=('Cycloid gear', 'Rounded clock-style teeth. A single gear, not a cycloidal drive.'),
  screw_gear=('Screw gear', 'Steeply angled teeth for crossing shafts. One gear of the pair.'),
  hypoid=('Hypoid gear', 'Bevel-style gear without the offset of a real hypoid.'),
  face_gear=('Face gear', 'A flat disc with spur teeth, not true face teeth.'),
  harmonic_drive=('Harmonic drive', 'The fine-toothed gear only, without ring and wave generator.')),
 kits_h='Two starter sets, ready to download',
 kits=[('Planetary set 3:1 or 5:1', 'Sun, three planets and a ring as separate STL files, plus two optional test gears for checking the fit. For a 5 mm D-shaft, such as many NEMA 17 motors. The ring is 93–98 mm wide and fits a 180 mm print bed.', 'Gears only. Motor, carrier, housing and pins are not included.'),
       ('GT2 pulley pair 2:1 (beta)', 'Pulleys with 20 and 40 teeth for a 6 mm GT2 belt and a 5 mm shaft.', 'Pulleys only. The groove is simplified and has not been tested with a belt.')],
 kits_note='The sets are checked in the computer model but have not been print-tested yet. For the planetary set, print the test gears first.',
 fmt_h='Six file formats', fmt_head=['Format', 'Use it for', 'Good to know'],
 fmt=[('STL', '3D printing', 'Works with most printers and slicers.'),
      ('3MF', '3D printing', 'Carries its unit, so the size is always millimetres.'),
      ('STEP', 'CAD', 'A solid made of flat faces, not smooth CAD surfaces.'),
      ('IGES', 'CAD reference', 'Edges only, not a solid.'),
      ('SVG', 'Laser cutting, illustration', 'The outline of one part in 2D.'),
      ('DXF', 'Laser cutting, CNC', 'The outline of one part in 2D.')],
 price_h='Free to start, one payment for Pro',
 plan_head=['', 'Free', 'Pro'],
 plan=[('Gear types and presets', 'All', 'All'), ('Exports', '3, then one short ad per export', 'Unlimited'),
       ('Ads', 'Only if you choose to watch one', 'None'), ('3D mesh', 'Standard', 'Finer'), ('Payment', 'None', 'Once, no subscription')],
 price_note='The price is shown in the app and in Google Play. Sharing a file you have already exported does not use another export.',
 faq_h='Questions and answers', faq_p='Didn’t find your answer? Write to',
 faq=[('Do I need to know CAD?', 'No. You enter numbers such as teeth and shaft size, and the app builds the model. The fields have short explanations.'),
      ('Will the gear fit my old one?', 'If it is an ordinary spur gear and you measure carefully, you have good chances. Printers differ, so print one gear and try it before you make more.'),
      ('How strong are printed gears?', 'It depends on material, size and print settings. The app gives advice but no guarantee. Do not use printed gears where a failure could hurt someone.'),
      ('Can I use inches?', 'Yes. You can switch between millimetres and inches.'),
      ('Are my designs uploaded?', 'No. Designs, measurements and files stay on your phone. There is no account and the camera is not used. If you choose to watch an ad, Google AdMob handles it, with a consent prompt where required.'),
      ('Does it work offline?', 'Yes, for designing and for exports that do not need an ad. Ads and purchases need a connection.'),
      ('I changed phones. Do I lose Pro?', 'No. Pro belongs to your Google account. Choose Restore purchases on the new phone. Saved designs stay on the old one.')],
 end_h='Make your first gear today', policy='Privacy policy', support='Support')

SV = dict(
 lang='sv', path='/sv/', other='/', other_lang='en', other_name='English', play=PLAY + '&hl=sv', home='/sv/',
 title='GearForge – 3D-kugghjul i Androidmobilen',
 desc='Konstruera kugghjul för 3D-utskrift i din Androidmobil. Ersätt ett trasigt kugghjul med hjälp av skjutmått, välj bland 14 typer och exportera STL, 3MF, STEP, IGES, SVG eller DXF.',
 skip='Hoppa till innehållet',
 nav=[('fix', 'Trasigt hjul'), ('app', 'Appen'), ('types', 'Kugghjulstyper'), ('formats', 'Filformat'), ('price', 'Pris'), ('faq', 'Frågor')],
 h1='Konstruera kugghjul i mobilen, klara att skriva ut',
 lead='GearForge gör några få mått till en 3D-modell av ett kugghjul. Mät en gammal del eller börja med en förinställning, granska den i 3D och exportera filen till skrivaren eller CAD-programmet.',
 cta='Hämta på Google Play', cta_note='Gratis med 3 exporter. Inget konto. Android 7 eller senare.',
 rig_alt='Två kugghjul som snurrar ihop, med delningscirklar och avståndet mellan axlarna',
 z1='Kuggar, ljust hjul', z2='Kuggar, mörkt hjul', ratio='Utväxling', dist='Axelavstånd', od='Ytterdiametrar',
 rig_note='Prova: dra i reglagen. Det här är en platt ritning i modul 1. Appen bygger hela 3D-delen.',
 fix_h='Ersätt ett trasigt kugghjul med skjutmått och antal kuggar',
 fix_p='Modulen bestämmer hur stort ett kugghjul är. Mät över topparna på det gamla hjulet och räkna kuggarna, så får du fram den här. Appen gör samma sak, lägger till axelhålet och öppnar en färdig 3D-modell.',
 fix_more='I appen kan du också utgå från delningsdiameter eller kuggdelning, kontrollera kuggdjupet och välja rund, D-formad, sexkantig eller fyrkantig axel eller axel med kilspår, med passningen Glid, Tajt eller Exakt.',
 d='Ytterdiameter, mm', z='Antal kuggar',
 fix_note='Gäller vanliga raka kugghjul med normal kugghöjd: modul = ytterdiameter ÷ (kuggar + 2).',
 app_h='Från idé till fil, steg för steg',
 app_p='Riktiga skärmbilder från appen. 3D-vyerna är förhandsvisningar av modellen.',
 shots=[('Börja med ett jobb', 'Laga ett hjul, skriv ut en planetväxel eller konstruera eget.'),
        ('Välj typ och förinställning', '44 förinställningar, och varje kort säger vad du får.'),
        ('Granska i 3D', 'Vrid, zooma, ändra ett värde, ångra. Måtten följer med direkt.'),
        ('Kontrollera före utskrift', 'Varnar för överhäng, för liten byggplatta och modellens begränsningar.'),
        ('Ladda ner hela satsen', 'Separata STL-filer och utskriftsinställningar i en ZIP.')],
 types_h='14 kugghjulstyper', types_p='Varje bild är ritad från en modell som appens egen geometrikod har byggt.',
 common='Vanliga typer', special='Specialtyper', simple='Förenklad modell',
 types_note='Förenklade modeller visar den allmänna formen men har inte den riktiga mekanismens exakta kuggform. Appen säger det innan du exporterar.',
 t=dict(
  spur=('Rakt kugghjul', 'Raka kuggar för parallella axlar.'),
  helical=('Snedskuret kugghjul', 'Vinklade kuggar som går tystare och mjukare.'),
  bevel=('Koniskt kugghjul', 'Ett koniskt hjul för axlar som möts i vinkel. Skriv ut två lika 45°-hjul för 1:1.'),
  rack=('Kuggstång och drev', 'Gör rotation till rak rörelse. Båda delarna ingår.'),
  planetary=('Planetväxel', 'Sol, ring och 2–6 planeter. Hög utväxling på liten yta.'),
  worm_pair=('Snäckväxel', 'Snäcka och hjul för korsande axlar, utan axelhål.'),
  internal_ring=('Invändigt ringhjul', 'Kuggar på insidan, till exempel för en planetväxel.'),
  compound=('Dubbelkugghjul', 'Två kugghjul i ett stycke med gemensamt axelhål.'),
  belt=('Remhjul för kuggrem', 'Två remhjul. Remmen visas men ingår inte. Beta: inte provat med riktig rem.'),
  cycloidal=('Cykloidhjul', 'Rundade kuggar som i klockor. Ett ensamt hjul, inte en cykloidväxel.'),
  screw_gear=('Skruvhjul', 'Kraftigt vinklade kuggar för korsande axlar. Ett av hjulen i paret.'),
  hypoid=('Hypoidhjul', 'Liknar ett koniskt hjul och saknar den riktiga hypoidens förskjutning.'),
  face_gear=('Plankugghjul', 'En platt skiva med raka kuggar, inte äkta plankuggar.'),
  harmonic_drive=('Spänningsvågsväxel', 'Bara det fintandade hjulet, utan ring och våggenerator.')),
 kits_h='Två startsatser, klara att ladda ner',
 kits=[('Planetväxelsats 3:1 eller 5:1', 'Sol, tre planeter och ring som separata STL-filer, plus två valfria provhjul för att testa passningen. För en 5 mm D-axel, som på många NEMA 17-motorer. Ringen är 93–98 mm bred och får plats på en byggplatta på 180 mm.', 'Endast kugghjul. Motor, planetbärare, hus och pinnar ingår inte.'),
       ('GT2-remhjulspar 2:1 (beta)', 'Remhjul med 20 och 40 kuggar för en 6 mm GT2-rem och en 5 mm axel.', 'Endast remhjul. Spåret är förenklat och har inte provats med rem.')],
 kits_note='Satserna är kontrollerade som datormodeller men har inte provats i utskrift än. Skriv ut provhjulen först när du gör planetväxeln.',
 fmt_h='Sex filformat', fmt_head=['Format', 'Används till', 'Bra att veta'],
 fmt=[('STL', '3D-utskrift', 'Fungerar med de flesta skrivare och slicers.'),
      ('3MF', '3D-utskrift', 'Har med sin enhet, så storleken är alltid i millimeter.'),
      ('STEP', 'CAD', 'En solid av plana ytor, inte släta CAD-ytor.'),
      ('IGES', 'Referens i CAD', 'Endast kanter, ingen solid.'),
      ('SVG', 'Laserskärning, illustration', 'Konturen av en del i 2D.'),
      ('DXF', 'Laserskärning, CNC', 'Konturen av en del i 2D.')],
 price_h='Börja gratis, betala en gång för Pro',
 plan_head=['', 'Gratis', 'Pro'],
 plan=[('Typer och förinställningar', 'Alla', 'Alla'), ('Exporter', '3, sedan en kort annons per export', 'Obegränsat'),
       ('Annonser', 'Bara om du själv väljer att se en', 'Inga'), ('3D-nät', 'Standard', 'Finare'), ('Betalning', 'Ingen', 'En gång, ingen prenumeration')],
 price_note='Priset visas i appen och i Google Play. Att dela en fil du redan har exporterat kostar ingen ny export.',
 faq_h='Frågor och svar', faq_p='Hittar du inte svaret? Skriv till',
 faq=[('Måste jag kunna CAD?', 'Nej. Du anger mått som antal kuggar och axelstorlek, så bygger appen modellen. Fälten har korta förklaringar.'),
      ('Kommer kugghjulet att passa?', 'Är det ett vanligt rakt kugghjul och du mäter noga är chansen god. Skrivare skiljer sig åt, så skriv ut ett hjul och prova innan du gör fler.'),
      ('Hur starka är utskrivna kugghjul?', 'Det beror på material, storlek och utskriftsinställningar. Appen ger råd men ingen garanti. Använd inte utskrivna kugghjul där någon kan skadas om de går sönder.'),
      ('Kan jag använda tum?', 'Ja. Du kan växla mellan millimeter och tum.'),
      ('Laddas mina konstruktioner upp?', 'Nej. Konstruktioner, mått och filer stannar i mobilen. Det finns inget konto och kameran används inte. Väljer du att se en annons sköts den av Google AdMob, med samtyckesfråga där det krävs.'),
      ('Fungerar appen utan internet?', 'Ja, för att konstruera och för exporter som inte kräver annons. Annonser och köp behöver uppkoppling.'),
      ('Jag har bytt mobil. Försvinner Pro?', 'Nej. Pro hör till ditt Google-konto. Välj att återställa köp i den nya mobilen. Sparade konstruktioner finns kvar i den gamla.')],
 end_h='Gör ditt första kugghjul i dag', policy='Integritetspolicy', support='Support')

e = html.escape

def head(c, extra=''):
    return f'''<!DOCTYPE html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(c['title'])}</title>
<meta name="description" content="{e(c['desc'])}">
<meta name="theme-color" content="#002b3f">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/barlow-semicondensed-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
{extra}</head>
'''

def types(c, keys):
    out = []
    for k in keys:
        n, d = c['t'][k]
        tag = f'<span class="tag">{e(c["simple"])}</span>' if k in SIMPLE else ''
        out.append(f'<li><img src="/img/types/{k}.webp" width="440" height="340" alt="" loading="lazy"><h4>{e(n)}</h4><p>{e(d)}</p>{tag}</li>')
    return '<ul class="types">\n' + '\n'.join(out) + '\n</ul>'

def page(c):
    L = c['lang']
    ld = {'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': 'GearForge – 3D Gear Generator',
          'operatingSystem': 'Android 7.0+', 'applicationCategory': 'DesignApplication', 'description': c['desc'],
          'url': URL + c['path'], 'installUrl': PLAY, 'image': URL + '/img/og.jpg', 'inLanguage': L,
          'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}}
    extra = f'''<link rel="canonical" href="{URL}{c['path']}">
<link rel="alternate" hreflang="en" href="{URL}/">
<link rel="alternate" hreflang="sv" href="{URL}/sv/">
<link rel="alternate" hreflang="x-default" href="{URL}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(c['title'])}">
<meta property="og:description" content="{e(c['desc'])}">
<meta property="og:url" content="{URL}{c['path']}">
<meta property="og:image" content="{URL}/img/og.jpg">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="500">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
'''
    nav = ''.join(f'<a href="#{i}">{e(t)}</a>' for i, t in c['nav'])
    shots = '\n'.join(f'<figure><img src="/img/app/{L}-{s}.webp" width="540" height="1130" alt="" loading="lazy"><figcaption><b>{e(t)}</b>{e(d)}</figcaption></figure>'
                      for s, (t, d) in zip(SHOTS, c['shots']))
    kits = ''.join(f'<div><h3>{e(a)}</h3><p>{e(b)}</p><p><strong>{e(d)}</strong></p></div>' for a, b, d in c['kits'])
    row = lambda r: f'<tr><th scope="row">{e(r[0])}</th>' + ''.join(f'<td>{e(x)}</td>' for x in r[1:]) + '</tr>'
    thead = lambda h: '<thead><tr>' + ''.join(f'<th scope="col">{e(x)}</th>' if x else '<td></td>' for x in h) + '</tr></thead>'
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in c['faq'])
    btn = f'<a class="btn" href="{e(c["play"])}">{e(c["cta"])}</a>'
    return head(c, extra) + f'''<body>
<a class="skip" href="#main">{e(c['skip'])}</a>
<header class="dark"><div class="in">
<a class="brand" href="{c['home']}"><img src="/img/logo.webp" width="34" height="34" alt="">GearForge</a>
<nav>{nav}</nav>
<a class="lang" href="{c['other']}" hreflang="{c['other_lang']}" lang="{c['other_lang']}">{c['other_name']}</a>
</div></header>
<main id="main">
<section class="dark band hero"><div class="in two">
<div><h1>{e(c['h1'])}</h1><p class="lead">{e(c['lead'])}</p>
<div class="act">{btn}<span class="note" style="margin:0">{e(c['cta_note'])}</span></div></div>
<div><div class="rig">
<svg id="rig" viewBox="0 0 160 100" role="img" aria-label="{e(c['rig_alt'])}"><image href="/img/types/planetary.webp" width="160" height="100"/></svg>
<div class="ctl"><div><label for="z1">{e(c['z1'])} <output id="o1" for="z1">18</output></label><input id="z1" type="range" min="14" max="50" value="18"></div>
<div><label for="z2">{e(c['z2'])} <output id="o2" for="z2">30</output></label><input id="z2" type="range" min="14" max="50" value="30"></div></div>
<dl class="res"><div><dt>{e(c['ratio'])}</dt><dd id="ratio">–</dd></div><div><dt>{e(c['dist'])}</dt><dd id="dist">–</dd></div><div><dt>{e(c['od'])}</dt><dd id="od">–</dd></div></dl>
</div><p class="note">{e(c['rig_note'])}</p></div>
</div></section>

<section class="pale band fix" id="fix"><div class="in two">
<div><h2>{e(c['fix_h'])}</h2><p class="lead">{e(c['fix_p'])}</p><p style="margin-top:16px;max-width:58ch">{e(c['fix_more'])}</p></div>
<div class="calc"><div class="f">
<label>{e(c['d'])}<input id="d" type="text" inputmode="decimal" value="{'32,8' if L == 'sv' else '32.8'}" autocomplete="off"></label>
<label>{e(c['z'])}<input id="z" type="text" inputmode="numeric" value="20" autocomplete="off"></label></div>
<div class="out" id="out" aria-live="polite"></div><p class="note">{e(c['fix_note'])}</p></div>
</div></section>

<section class="dark band" id="app"><div class="in">
<h2>{e(c['app_h'])}</h2><p class="lead">{e(c['app_p'])}</p>
<div class="shots" tabindex="0" role="group" aria-label="{e(c['app_h'])}">
{shots}
</div></div></section>

<section class="band" id="types"><div class="in">
<h2>{e(c['types_h'])}</h2><p class="lead">{e(c['types_p'])}</p>
<h3 class="sub">{e(c['common'])}</h3>
{types(c, COMMON)}
<h3 class="sub">{e(c['special'])}</h3>
{types(c, SPECIAL)}
<p class="note" style="margin-top:32px">{e(c['types_note'])}</p>
</div></section>

<section class="pale band" id="kits"><div class="in">
<h2>{e(c['kits_h'])}</h2><div class="kits">{kits}</div><p class="note" style="margin-top:28px">{e(c['kits_note'])}</p>
</div></section>

<section class="band" id="formats"><div class="in">
<h2>{e(c['fmt_h'])}</h2>
<table class="fmt">{thead(c['fmt_head'])}<tbody>{''.join(map(row, c['fmt']))}</tbody></table>
</div></section>

<section class="pale band" id="price"><div class="in">
<h2>{e(c['price_h'])}</h2>
<table class="plan">{thead(c['plan_head'])}<tbody>{''.join(map(row, c['plan']))}</tbody></table>
<p class="note">{e(c['price_note'])}</p>
</div></section>

<section class="band" id="faq"><div class="in two faqg">
<div><h2>{e(c['faq_h'])}</h2><p class="lead">{e(c['faq_p'])} <a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div>{faq}</div>
</div></section>

<section class="dark band"><div class="in"><h2>{e(c['end_h'])}</h2>
<div class="act">{btn}<span class="note" style="margin:0">{e(c['cta_note'])}</span></div></div></section>
</main>
<footer class="dark"><div class="in"><span>© 2026 GearForge</span>
<a href="{POLICY}">{e(c['policy'])}</a><a href="mailto:{MAIL}">{e(c['support'])}: {MAIL}</a></div></footer>
<script src="/app.js"></script>
</body>
</html>
'''

def put(p, s): open(p, 'w', encoding='utf-8', newline='\n').write(s)
def soft(s):  # soft hyphens for long Swedish words on narrow phones
    for w in ('Spännings|vågs|växel', 'förinställ|ningar', 'prenume|ration'):
        s = s.replace('>' + w.replace('|', ''), '>' + w.replace('|', '&shy;')).replace(' ' + w.replace('|', '') + '<', ' ' + w.replace('|', '&shy;') + '<')
    return s
put('index.html', page(EN)); put('sv/index.html', soft(page(SV)))
nf = dict(EN, title='Page not found – GearForge')
put('404.html', head(nf, '<meta name="robots" content="noindex">\n') + '''<body class="dark"><main class="band"><div class="in">
<h1>This page does not exist</h1><p class="lead">The address may be wrong, or the page has moved.<br><span lang="sv">Sidan finns inte. Adressen kan vara fel, eller så har sidan flyttat.</span></p>
<div class="act"><a class="btn" href="/">GearForge in English</a><a class="btn" href="/sv/" lang="sv">GearForge på svenska</a></div></div></main></body></html>
''')
put('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
put('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'<url><loc>{URL}{p}</loc></url>\n' for p in ('/', '/sv/')) + '</urlset>\n')
