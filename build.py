#!/usr/bin/env python3
"""Generates the static ChacotaMix site (pt-BR at /, English at /en/). No external fonts, scripts, cookies or tracking.

Run: python3 build.py   (writes index.html, suporte.html, privacidade.html and en/*.html next to this file)
The Mac download button is filled in the browser from releases.json, which scripts/release-mac.sh in the app repo updates.
"""
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parent
IPHONE = "https://apps.apple.com/app/id6838121840"
REPO = "https://github.com/rodriigovieira/chacotamix"

T = {
  "pt": {
    "lang": "pt-BR", "dir": "", "other": "en/", "other_label": "English", "other_lang": "en",
    "title": "ChacotaMix: app de DJ para Mac, iPhone e Android",
    "desc": "ChacotaMix é um app de DJ para Mac, iPhone e Android, com suporte à controladora Pioneer DDJ-FLX4.",
    "nav": [("#recursos", "Recursos"), ("#flx4", "DDJ-FLX4"), ("#baixar", "Baixar"), ("suporte.html", "Suporte")],
    "hero_h": "Mixe músicas no Mac, no iPhone e no Android.",
    "hero_p": "ChacotaMix é um app de DJ simples de usar, com letras grandes e fáceis de ler, que funciona com a controladora Pioneer DDJ-FLX4.",
    "hero_cta": "Baixar",
    "features_h": "Recursos",
    "features": [
      ("SYNC que segura a batida", "Aperte SYNC e as duas músicas ficam no mesmo tempo, durante a mixagem inteira."),
      ("Indicador grande de batida", "Um número grande mostra se as batidas dos decks A e B estão alinhadas. Verde quer dizer alinhado."),
      ("Visão de longe", "Ao girar o BROWSE, a música escolhida aparece enorme na tela, com BPM, tom e duração, para ler de longe."),
      ("Modo controladora", "Com a controladora ligada, o app esconde o mixer da tela e deixa os decks e as ondas maiores."),
      ("Ganho automático", "As músicas saem no mesmo volume, sem uma estourar e a outra sumir."),
      ("Faixa de voz", "Uma faixa mostra onde tem voz na música, para não juntar duas vozes na mixagem."),
      ("Biblioteca do app", "No Mac, as músicas importadas são copiadas para a biblioteca do app. Se você apagar ou mover o arquivo original, a música continua tocando."),
      ("Importação rápida", "Arraste uma pasta: cada música aparece na hora, com o progresso, e a música que está tocando não para."),
    ],
    "shots": [
      ("img/far-view.jpg", "Visão de longe: a música escolhida aparece enorme, com BPM, tom e duração."),
      ("img/decks.jpg", "Dois decks tocando, com ondas grandes e a lista de músicas."),
      ("img/tempo.jpg", "Ao mexer no TEMPO, o BPM aparece grande, comparado com o outro deck."),
      ("img/settings.jpg", "Ajustes da visão de longe."),
    ],
    "shots_note": "Imagens do app no Mac com músicas de demonstração.",
    "flx4_h": "Feito para a Pioneer DDJ-FLX4",
    "flx4_p": [
      "Ligue a DDJ-FLX4 no USB e pronto: os decks, o mixer, os pads, o BROWSE e o LOAD funcionam direto.",
      "No Mac, a música sai pela FLX4 e você ouve a pré-escuta no fone (CUE). Também dá para tocar numa caixa Bluetooth e usar a FLX4 só para o fone.",
      "No Android, ligue a DDJ-FLX4 por USB para controlar os decks e ouvir a pré-escuta no fone, com a mixagem saindo nas caixas.",
    ],
    "dl_h": "Baixar",
    "dl_mac": "Mac", "dl_mac_req": "macOS 14 ou mais novo",
    "dl_soon": "Em breve", "dl_button": "Baixar para Mac", "dl_version": "Versão",
    "dl_iphone": "iPhone", "dl_iphone_btn": "Abrir na App Store",
    "dl_android": "Android", "dl_android_txt": "Em breve na Google Play.",
    "dl_note_h": "Primeira vez no Mac",
    "dl_note": [
      "Abra o arquivo .dmg e arraste o ChacotaMix para a pasta Aplicativos.",
      "Se o Mac disser que não pode abrir o app: abra Ajustes do Sistema → Privacidade e Segurança, desça até o aviso do ChacotaMix e clique em <b>Abrir mesmo assim</b>.",
    ],
    "dl_checksum": "Código de verificação (SHA-256)",
    "dl_all": "Todas as versões",
    "support_link": "Suporte", "privacy_link": "Privacidade",
    "footer": "ChacotaMix. Sem anúncios, sem cookies, sem rastreamento neste site.",
    "support_title": "Suporte",
    "support_body": [
      "Precisa de ajuda, achou um problema ou quer pedir um recurso? Abra um pedido no GitHub:",
      f'<a class="btn" href="{REPO}/issues">Abrir um pedido de suporte</a>',
      "Diga qual aparelho você usa (Mac, iPhone ou Android), a versão do app e o que aconteceu.",
      "Não coloque e-mail, senha nem outros dados pessoais no pedido: ele é público.",
    ],
    "privacy_title": "Privacidade",
    "privacy_body": [
      ("O que fica no seu aparelho", [
        "Suas músicas, as análises (BPM, tom, ondas, pontos de CUE), as playlists, as gravações e os ajustes ficam guardados no próprio aparelho.",
        "No Mac, as músicas importadas são copiadas para a pasta do app.",
      ]),
      ("Conta e nuvem (opcional)", [
        "Você pode usar o app sem conta.",
        "Se você entrar com uma conta (código por e-mail, Google ou Apple), guardamos o seu e-mail para o login.",
        "Com a conta, a biblioteca (títulos, artistas, análises, playlists) e os arquivos de áudio que você enviar ficam guardados na nuvem, para aparecer nos seus outros aparelhos.",
        "Se você compartilhar uma música com outra pessoa, ela recebe o arquivo e a análise dessa música.",
        "Você pode apagar a conta pelo app. Isso apaga os dados da conta na nuvem.",
      ]),
      ("Microfone", [
        "O app só usa o microfone quando você mede o atraso de uma caixa Bluetooth, por alguns segundos. Nada é gravado nem enviado.",
      ]),
      ("Dados de desempenho", [
        "O app envia resumos de desempenho (modelo do aparelho, versão do sistema, versão do app e números como travadas e uso de memória), para acharmos e corrigirmos problemas. Esses resumos não têm suas músicas nem textos.",
      ]),
      ("O que não fazemos", [
        "Não mostramos anúncios e não vendemos dados.",
        "Este site não usa cookies, rastreamento nem fontes ou scripts de terceiros.",
      ]),
      ("Dúvidas", [
        f'Fale com a gente pela página de <a href="suporte.html">suporte</a>.',
      ]),
    ],
    "updated": "Atualizado em 15/12/2026.",
    "support_file": "suporte.html", "privacy_file": "privacidade.html",
  },
  "en": {
    "lang": "en", "dir": "en/", "other": "../", "other_label": "Português", "other_lang": "pt-BR",
    "title": "ChacotaMix: a DJ app for Mac, iPhone and Android",
    "desc": "ChacotaMix is a DJ app for Mac, iPhone and Android with Pioneer DDJ-FLX4 support.",
    "nav": [("#features", "Features"), ("#flx4", "DDJ-FLX4"), ("#download", "Download"), ("support.html", "Support")],
    "hero_h": "Mix music on your Mac, iPhone and Android.",
    "hero_p": "ChacotaMix is an easy DJ app with big, easy-to-read text that works with the Pioneer DDJ-FLX4 controller.",
    "hero_cta": "Download",
    "features_h": "Features",
    "features": [
      ("SYNC that holds the beat", "Press SYNC and both songs stay at the same tempo for the whole blend."),
      ("Big beat indicator", "A big number shows whether decks A and B are on the beat. Green means aligned."),
      ("Far view", "Turn BROWSE and the selected song fills the screen, with BPM, key and length, readable from across the room."),
      ("Controller mode", "With a controller plugged in, the on-screen mixer hides and the decks and waveforms get bigger."),
      ("Auto-gain", "Songs play at the same loudness: no track blasting while the next one disappears."),
      ("Vocal lane", "A strip shows where the singing is, so you don't stack two vocals in a mix."),
      ("Managed library", "On the Mac, imported songs are copied into the app's own library. Delete or move the original and the song still plays."),
      ("Fast import", "Drop a folder: each song shows up at once with its progress, and the playing song never stops."),
    ],
    "shots": [
      ("../img/far-view.jpg", "Far view: the selected song, huge, with BPM, key and length."),
      ("../img/decks.jpg", "Two decks playing, with big waveforms and the track list."),
      ("../img/tempo.jpg", "Moving TEMPO shows the BPM big, compared with the other deck."),
      ("../img/settings.jpg", "Far view settings."),
    ],
    "shots_note": "Screenshots from the Mac app with demo tracks.",
    "flx4_h": "Made for the Pioneer DDJ-FLX4",
    "flx4_p": [
      "Plug the DDJ-FLX4 in over USB and go: decks, mixer, pads, BROWSE and LOAD work right away.",
      "On the Mac the mix plays through the FLX4 and you pre-listen on headphones (CUE). You can also play through a Bluetooth speaker and use the FLX4 for headphones only.",
      "On Android, plug the DDJ-FLX4 in over USB to control the decks and cue on headphones while the mix plays on the speakers.",
    ],
    "dl_h": "Download",
    "dl_mac": "Mac", "dl_mac_req": "macOS 14 or later",
    "dl_soon": "Coming soon", "dl_button": "Download for Mac", "dl_version": "Version",
    "dl_iphone": "iPhone", "dl_iphone_btn": "Open in the App Store",
    "dl_android": "Android", "dl_android_txt": "Coming soon to Google Play.",
    "dl_note_h": "First time on the Mac",
    "dl_note": [
      "Open the .dmg file and drag ChacotaMix into Applications.",
      "If the Mac says it can't open the app: open System Settings → Privacy &amp; Security, scroll to the ChacotaMix message and click <b>Open Anyway</b>.",
    ],
    "dl_checksum": "Checksum (SHA-256)",
    "dl_all": "All versions",
    "support_link": "Support", "privacy_link": "Privacy",
    "footer": "ChacotaMix. No ads, no cookies, no tracking on this site.",
    "support_title": "Support",
    "support_body": [
      "Need help, found a problem or want to ask for a feature? Open a request on GitHub:",
      f'<a class="btn" href="{REPO}/issues">Open a support request</a>',
      "Say which device you use (Mac, iPhone or Android), the app version and what happened.",
      "Don't put your email, passwords or other personal data in the request: it is public.",
    ],
    "privacy_title": "Privacy",
    "privacy_body": [
      ("What stays on your device", [
        "Your songs, their analysis (BPM, key, waveforms, CUE points), playlists, recordings and settings are kept on the device.",
        "On the Mac, imported songs are copied into the app's folder.",
      ]),
      ("Account and cloud (optional)", [
        "You can use the app without an account.",
        "If you sign in (email code, Google or Apple), we keep your email address for signing in.",
        "With an account, your library (titles, artists, analysis, playlists) and the audio files you upload are kept in the cloud so they show up on your other devices.",
        "If you share a song with someone, they receive that song's file and analysis.",
        "You can delete your account in the app. That deletes the account's data in the cloud.",
      ]),
      ("Microphone", [
        "The app uses the microphone only when you measure a Bluetooth speaker's delay, for a few seconds. Nothing is recorded or sent.",
      ]),
      ("Performance data", [
        "The app sends performance summaries (device model, OS version, app version and numbers such as stalls and memory use) so we can find and fix problems. They contain no songs and no text.",
      ]),
      ("What we don't do", [
        "We show no ads and sell no data.",
        "This site uses no cookies, no tracking and no third-party fonts or scripts.",
      ]),
      ("Questions", [
        'Contact us through the <a href="support.html">support</a> page.',
      ]),
    ],
    "updated": "Updated 2026-12-15.",
    "support_file": "support.html", "privacy_file": "privacy.html",
  },
}

CSS = """
:root{--bg:#0E1015;--surface:#171A21;--raised:#20242D;--border:#3A4252;--text:#F4F6FA;--muted:#C3CAD8;--accent:#A99CFF;--a:#2EC4C9;--b:#FF9F1C;--ok:#3DDC84}
*{box-sizing:border-box}
html{font-size:22px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;line-height:1.55}
a{color:var(--accent);text-underline-offset:.18em}
a:focus-visible,.btn:focus-visible{outline:4px solid var(--b);outline-offset:3px}
.wrap{max-width:1100px;margin:0 auto;padding:0 1.2rem}
header{border-bottom:2px solid var(--border);background:var(--surface)}
header .wrap{display:flex;align-items:center;gap:1rem;flex-wrap:wrap;padding-top:.7rem;padding-bottom:.7rem}
.brand{display:flex;align-items:center;gap:.6rem;font-weight:800;font-size:1.4rem;color:var(--text);text-decoration:none}
.brand img{width:2.2rem;height:2.2rem}
nav{display:flex;gap:1.1rem;flex-wrap:wrap;margin-left:auto;align-items:center}
nav a{color:var(--text);font-weight:700;text-decoration:none;padding:.3rem 0}
nav a:hover{text-decoration:underline}
.lang{border:2px solid var(--accent);border-radius:.5rem;padding:.25rem .7rem!important;color:var(--accent)!important}
h1{font-size:2.6rem;line-height:1.15;margin:0 0 1rem}
h2{font-size:2rem;margin:0 0 1.2rem}
h3{font-size:1.3rem;margin:0 0 .4rem}
section{padding:3rem 0;border-bottom:2px solid var(--border)}
.hero{display:grid;grid-template-columns:1fr auto;gap:2rem;align-items:center}
.hero p{font-size:1.25rem;color:var(--muted);margin:0 0 1.6rem}
.hero img{width:220px;height:220px}
.btn{display:inline-block;background:var(--accent);color:#0E1015;font-weight:800;font-size:1.2rem;padding:.8rem 1.4rem;border-radius:.7rem;text-decoration:none;border:0}
.btn:hover{filter:brightness(1.1)}
.btn.off{background:var(--raised);color:var(--muted);border:2px solid var(--border);cursor:default}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:1.2rem}
.card{background:var(--surface);border:2px solid var(--border);border-radius:1rem;padding:1.2rem 1.3rem}
.card p{margin:0;color:var(--muted)}
.shots{display:grid;gap:1.8rem;margin-top:2rem}
figure{margin:0}
figure img{width:100%;height:auto;border-radius:.8rem;border:2px solid var(--border);display:block}
figcaption{margin-top:.5rem;font-size:1.05rem;color:var(--muted)}
.note{color:var(--muted);font-size:.95rem}
.dl{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:1.2rem}
.dl .card{display:flex;flex-direction:column;gap:.8rem}
.dl h3{font-size:1.6rem}
.meta{color:var(--muted);font-size:.95rem;word-break:break-all}
.steps{background:var(--surface);border:2px solid var(--b);border-radius:1rem;padding:1.2rem 1.4rem;margin-top:1.6rem}
.steps ol{margin:.4rem 0 0;padding-left:1.4rem}
.steps li{margin:.4rem 0}
.prose p,.prose ul{max-width:860px}
.prose h2{margin-top:2.2rem;font-size:1.5rem}
.prose li{margin:.4rem 0}
footer{padding:2rem 0 3rem;color:var(--muted)}
footer a{margin-right:1.2rem}
@media (max-width:720px){html{font-size:20px}.hero{grid-template-columns:1fr}.hero img{width:140px;height:140px;order:-1}h1{font-size:2.1rem}}
"""

JS = """
(function(){
  var el=document.getElementById('mac-dl'); if(!el) return;
  var base=el.getAttribute('data-base');
  fetch(base+'releases.json',{cache:'no-store'}).then(function(r){return r.json()}).then(function(j){
    var m=j&&j.mac; if(!m||!m.url) return;
    var a=document.getElementById('mac-btn');
    a.href=m.url; a.className='btn'; a.removeAttribute('aria-disabled'); a.textContent=el.getAttribute('data-label');
    document.getElementById('mac-ver').textContent=el.getAttribute('data-ver')+' '+m.version+(m.date?' · '+m.date:'');
    if(m.sha256){var s=document.getElementById('mac-sha'); s.textContent=el.getAttribute('data-sha')+': '+m.sha256; s.hidden=false;}
  }).catch(function(){});
})();
"""


def head(t, title, depth):
  up = "../" if depth else ""
  return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(t['desc'])}">
<meta name="referrer" content="no-referrer">
<link rel="icon" type="image/png" href="{up}favicon.png">
<link rel="apple-touch-icon" href="{up}img/icon-180.png">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
"""


def header(t, depth, other_href):
  up = "../" if depth else ""
  home = "./" if not depth else "./"
  links = "".join(f'<a href="{(home + h) if h.startswith("#") else h}">{n}</a>' for h, n in t["nav"])
  return f"""<header><div class="wrap">
<a class="brand" href="{home}"><img src="{up}img/mark.svg" alt="" width="44" height="44">ChacotaMix</a>
<nav aria-label="menu">{links}<a class="lang" href="{other_href}" hreflang="{t['other_lang']}" lang="{t['other_lang']}">{t['other_label']}</a></nav>
</div></header>
"""


def footer(t):
  return f"""<footer><div class="wrap">
<p><a href="{t['support_file']}">{t['support_link']}</a><a href="{t['privacy_file']}">{t['privacy_link']}</a><a href="{REPO}/releases">{t['dl_all']}</a></p>
<p>{t['footer']}</p>
</div></footer>
"""


def index(key):
  t = T[key]; depth = 1 if t["dir"] else 0; up = "../" if depth else ""
  fid = "recursos" if key == "pt" else "features"; did = "baixar" if key == "pt" else "download"
  feats = "".join(f'<div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in t["features"])
  shots = "".join(f'<figure><img src="{src}" alt="{html.escape(cap)}" loading="lazy"><figcaption>{cap}</figcaption></figure>' for src, cap in t["shots"])
  flx = "".join(f"<p>{p}</p>" for p in t["flx4_p"])
  note = "".join(f"<li>{n}</li>" for n in t["dl_note"])
  other = t["other"]
  return head(t, t["title"], depth) + header(t, depth, other) + f"""<main>
<section><div class="wrap hero">
<div><h1>{t['hero_h']}</h1><p>{t['hero_p']}</p><a class="btn" href="#{did}">{t['hero_cta']}</a></div>
<img src="{up}img/icon-256.png" alt="" width="220" height="220">
</div></section>
<section id="{fid}"><div class="wrap">
<h2>{t['features_h']}</h2>
<div class="grid">{feats}</div>
<div class="shots">{shots}</div>
<p class="note">{t['shots_note']}</p>
</div></section>
<section id="flx4"><div class="wrap prose">
<h2>{t['flx4_h']}</h2>{flx}
</div></section>
<section id="{did}"><div class="wrap">
<h2>{t['dl_h']}</h2>
<div class="dl">
<div class="card" id="mac-dl" data-base="{up}" data-label="{t['dl_button']}" data-ver="{t['dl_version']}" data-sha="{t['dl_checksum']}">
<h3>{t['dl_mac']}</h3>
<a class="btn off" id="mac-btn" aria-disabled="true">{t['dl_soon']}</a>
<div class="meta" id="mac-ver"></div>
<div class="meta" id="mac-sha" hidden></div>
<div class="meta">{t['dl_mac_req']} · <a href="{REPO}/releases">{t['dl_all']}</a></div>
</div>
<div class="card"><h3>{t['dl_iphone']}</h3><a class="btn" href="{IPHONE}">{t['dl_iphone_btn']}</a></div>
<div class="card"><h3>{t['dl_android']}</h3><a class="btn off" aria-disabled="true">{t['dl_soon']}</a><div class="meta">{t['dl_android_txt']}</div></div>
</div>
<div class="steps"><h3>{t['dl_note_h']}</h3><ol>{note}</ol></div>
</div></section>
</main>
""" + footer(t) + f"<script src=\"{up}site.js\"></script>\n</body></html>\n"


def page(key, kind):
  t = T[key]; depth = 1 if t["dir"] else 0
  title = t[f"{kind}_title"]
  other = T["en" if key == "pt" else "pt"][f"{kind}_file"]
  other = ("en/" + other) if key == "pt" else ("../" + other)
  if kind == "support":
    body = "".join(f"<p>{p}</p>" for p in t["support_body"])
  else:
    body = "".join(f"<h2>{h}</h2><ul>" + "".join(f"<li>{li}</li>" for li in items) + "</ul>" for h, items in t["privacy_body"])
    body += f'<p class="note">{t["updated"]}</p>'
  return head(t, f"{title} · ChacotaMix", depth) + header(t, depth, other) + f"""<main><section><div class="wrap prose">
<h1>{title}</h1>
{body}
</div></section></main>
""" + footer(t) + "</body></html>\n"


def main():
  (ROOT / "en").mkdir(exist_ok=True)
  (ROOT / "style.css").write_text(CSS.lstrip())
  (ROOT / "site.js").write_text(JS.lstrip())
  (ROOT / "index.html").write_text(index("pt"))
  (ROOT / "en/index.html").write_text(index("en"))
  for key in ("pt", "en"):
    t = T[key]
    (ROOT / t["dir"] / t["support_file"]).write_text(page(key, "support"))
    (ROOT / t["dir"] / t["privacy_file"]).write_text(page(key, "privacy"))
  rel = ROOT / "releases.json"
  if not rel.exists():
    rel.write_text('{\n  "mac": null\n}\n')
  (ROOT / ".nojekyll").write_text("")
  print("built", ROOT)


if __name__ == "__main__":
  main()
