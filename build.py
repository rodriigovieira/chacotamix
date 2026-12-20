#!/usr/bin/env python3
"""Generates the static ChacotaMix site (pt-BR at /, English at /en/). No external fonts, scripts, cookies or tracking.

Run: python3 build.py   (writes index.html, suporte.html, privacidade.html and en/*.html next to this file)
The Mac download button is filled in the browser from releases.json, which scripts/release-mac.sh in the app repo updates.
"""
from pathlib import Path
import html
import json

ROOT = Path(__file__).resolve().parent
# A visible "to be confirmed" marker for facts the code and the current site don't state. Search for "CONFIRMAR".
def C(s):
  return f'<mark class="todo">[CONFIRMAR: {s}]</mark>'
# The production backend the apps use (public, also in the app binaries). The deletion page talks to it from the browser.
CONVEX = "https://nautical-horse-908.convex.cloud"
IPHONE = "https://apps.apple.com/app/id6838121840"
REPO = "https://github.com/rodriigovieira/chacotamix"

T = {
  "pt": {
    "lang": "pt-BR", "dir": "", "other": "en/", "other_label": "English", "other_lang": "en",
    "title": "ChacotaMix: app de DJ para Mac, Windows, iPhone e Android",
    "desc": "Mixe músicas em dois decks e grave seus sets no Mac, Windows, iPhone e Android.",
    "nav": [("#recursos", "Recursos"), ("#flx4", "DDJ-FLX4"), ("#baixar", "Baixar"), ("suporte.html", "Suporte")],
    "hero_h": "Mixe músicas no Mac, no Windows, no iPhone e no Android.",
    "hero_p": "Dois decks, letras grandes e controles fáceis de ler. Importe suas músicas, sincronize as batidas e grave seu set.",
    "hero_cta": "Baixar",
    "features_h": "Recursos",
    "features": [
      ("SYNC que segura a batida", "Aperte SYNC e as duas músicas ficam no mesmo tempo, durante a mixagem inteira."),
      ("Indicador grande de batida", "Um número grande mostra se as batidas dos decks A e B estão alinhadas. Verde quer dizer alinhado."),
      ("Visão de longe", "Ao girar o BROWSE, a música escolhida aparece enorme na tela, com BPM, tom e duração, para ler de longe."),
      ("Modo controladora", "Com a controladora ligada, o app esconde o mixer da tela e deixa os decks e as ondas maiores."),
      ("Ganho automático", "As músicas saem no mesmo volume, sem uma estourar e a outra sumir."),
      ("Faixa de voz", "Uma faixa mostra onde tem voz na música, para não juntar duas vozes na mixagem."),
      ("Biblioteca do app", "No Mac e no Windows, as músicas importadas são copiadas para a biblioteca do app. Se você apagar ou mover o arquivo original, a música continua tocando."),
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
      "No Windows, use o mouse e o teclado. Esta versão ainda não aceita a DDJ-FLX4.",
      "Nos aparelhos compatíveis, ligue a DDJ-FLX4 no USB e pronto: os decks, o mixer, os pads, o BROWSE e o LOAD funcionam direto.",
      "No Mac, a música sai pela FLX4 e você ouve a pré-escuta no fone (CUE). Também dá para tocar numa caixa Bluetooth e usar a FLX4 só para o fone.",
      "No Android, ligue a DDJ-FLX4 por USB para controlar os decks e ouvir a pré-escuta no fone, com a mixagem saindo nas caixas.",
    ],
    "dl_h": "Baixar",
    "win_btn": "Baixar para Windows",
    "win_h": "Primeira vez no Windows",
    "win_note": [
      "Abra o instalador .exe e confira o nome do fornecedor, <b>SOLUCOES RODRIGO RODRIGUES Ltda</b>.",
      "Clique em <b>Instalar</b> e abra o ChacotaMix pelo menu Iniciar.",
      "Use <kbd>Ctrl + O</kbd> para importar músicas. Na tela de decks, <kbd>A</kbd> e <kbd>B</kbd> tocam ou pausam cada deck.",
      "Esta versão usa mouse e teclado e exporta em WAV. O controle pela DDJ-FLX4 e a detecção de voz ainda não estão disponíveis no Windows.",
    ],
    "dl_mac": "Mac", "dl_mac_req": "macOS 14 ou mais novo",
    "dl_soon": "Em breve", "dl_button": "Baixar para Mac", "dl_version": "Versão",
    "dl_iphone": "iPhone", "dl_iphone_btn": "Abrir na App Store",
    "dl_android": "Android", "dl_android_txt": "Em breve na Google Play.",
    "dl_note_h": "Primeira vez no Mac",
    "dl_note": [
      "Abra o arquivo .dmg e arraste o ChacotaMix para a pasta Aplicativos.",
      "Na primeira vez, o Mac pergunta se você quer abrir um app baixado da internet: clique em <b>Abrir</b>.",
    ],
    "dl_checksum": "Código de verificação (SHA-256)",
    "dl_all": "Todas as versões",
    "support_link": "Suporte", "privacy_link": "Privacidade",
    "footer": "ChacotaMix. Sem anúncios, sem cookies, sem rastreamento neste site.",
    "support_title": "Suporte",
    "support_body": [
      "Precisa de ajuda, achou um problema ou quer pedir um recurso? Abra um pedido no GitHub:",
      f'<a class="btn" href="{REPO}/issues">Abrir um pedido de suporte</a>',
      "Diga qual aparelho você usa (Mac, Windows, iPhone ou Android), a versão do app e o que aconteceu.",
      "Não coloque e-mail, senha nem outros dados pessoais no pedido: ele é público.",
      'Para excluir a sua conta e os dados dela, veja <a href="excluir-conta.html">Excluir conta</a>. Sobre os seus dados, veja <a href="privacidade.html">Privacidade</a>.',
    ],
    "privacy_title": "Privacidade",
    "privacy_body": [
      ("Resumo", [
        "Você pode usar o ChacotaMix sem conta. Sem conta, suas músicas e a biblioteca ficam só no seu aparelho.",
        "Não mostramos anúncios, não usamos ID de publicidade e não vendemos dados.",
        "Você pode excluir a conta no app ou pela página <a href=\"excluir-conta.html\">Excluir conta</a>, sem o app.",
      ]),
      ("O que fica só no seu aparelho", [
        "Suas músicas, as análises (BPM, tom, ondas, pontos de CUE), as playlists, as gravações e os ajustes ficam guardados no próprio aparelho.",
        "A análise das músicas, inclusive a detecção de voz (a faixa de voz), é feita no próprio aparelho. O áudio não é enviado para isso.",
        "No Mac e no Windows, as músicas importadas são copiadas para a pasta do app.",
      ]),
      ("Conta (opcional)", [
        "Para entrar, você usa um código por e-mail, o Google ou a Apple.",
        "Guardamos o seu e-mail (quando ele é confirmado), o nome de exibição e o nome de usuário (@nome). Você pode mudar os dois no app.",
        "Se você entrar com o Google, guardamos também o nome e o link da foto do perfil que o Google envia. Se entrar com a Apple, guardamos o nome que a Apple envia no primeiro login. Com “Ocultar meu e-mail”, guardamos o endereço que a Apple cria para o app.",
        "Para cada aparelho conectado à conta, guardamos o tipo (Mac, Windows, iPhone ou Android), o nome do computador no Mac e quando ele foi usado pela última vez. A chave de acesso do aparelho é guardada só de forma cifrada (hash).",
        "Quem compartilha músicas com você, ou procura o seu @nome exato ou o seu e-mail exato para compartilhar, vê o seu nome de exibição e o seu @nome. O seu e-mail não é mostrado para outras pessoas.",
      ]),
      ("Biblioteca e músicas na nuvem (com conta)", [
        "Com a conta, a biblioteca (títulos, artistas, nomes dos arquivos, duração, análises, pontos de CUE, anotações e playlists) fica guardada no nosso banco de dados na Convex, para aparecer nos seus outros aparelhos.",
        "Os arquivos de áudio que você envia para a nuvem ficam guardados no Cloudflare R2. Um mesmo arquivo é guardado uma vez só, mesmo que mais de uma pessoa tenha essa música.",
        "Tudo é enviado por conexão cifrada (HTTPS).",
      ]),
      ("Compartilhar músicas", [
        "Quando você compartilha uma música com uma pessoa, ela recebe o arquivo, a análise dessa música, a sua mensagem (se escrever uma) e o seu nome de exibição e @nome.",
        "Com um link de compartilhamento, quem abre o link vê numa página o título, o artista, o BPM, quem enviou e a mensagem. O link vale 7 dias (você pode escolher até 30) e serve para até 20 pessoas. Você pode cancelar um compartilhamento no app.",
        "Quem já adicionou a música à própria biblioteca continua com ela, mesmo que você cancele o compartilhamento ou exclua a sua conta.",
        "Se você denunciar uma música recebida, guardamos a denúncia (quem denunciou, a música compartilhada e o motivo) para análise.",
      ]),
      ("Câmera", [
        "No celular, a câmera é usada só para ler o código QR que conecta o celular ao computador. A imagem é lida no próprio aparelho e não é guardada nem enviada. Também dá para digitar o código.",
        "No Android, a leitura do QR usa o Google ML Kit, que roda no próprio aparelho. Segundo o Google, o ML Kit envia ao Google, por conexão cifrada (HTTPS), dados de diagnóstico e uso: informações do aparelho (fabricante, modelo, versão do sistema), do app (nome do pacote e versão), um identificador por instalação que, segundo o Google, não serve para identificar você nem o aparelho, e métricas de desempenho, configuração e códigos de erro. O Google diz que não repassa esses dados a terceiros. A imagem da câmera não está nessa lista. Fonte: página “ML Kit data disclosure” do Google. No iPhone, a leitura usa o leitor da própria Apple (Vision), sem o ML Kit. " + "O app só liga o leitor de QR quando você abre a tela de parear.",
      ]),
      ("Microfone", [
        "Só no Mac: o app usa o microfone quando você mede o atraso de uma caixa Bluetooth, por alguns segundos. Nada é gravado nem enviado. O app de celular não usa o microfone.",
      ]),
      ("Notificações", [
        "O aviso “alguém compartilhou uma música com você” pode ser desligado em Ajustes → Conta → “Avisar quando alguém compartilhar uma música comigo”.",
        "No Android, o próprio app pergunta ao nosso servidor, de tempos em tempos, se chegou música nova, e mostra o aviso no celular. Não usamos o serviço de notificações do Google.",
        "No iPhone, os avisos chegam pelo serviço de notificações da Apple. Para isso guardamos o código de notificação do aparelho e o idioma do aviso. No Mac, o app mostra o aviso enquanto está aberto.",
        "O código de notificação é apagado quando você sai da conta naquele aparelho ou exclui a conta.",
        "Guardamos um registro de cada aviso (para quem, de quem, título e texto do aviso). Ele é apagado automaticamente depois de 7 dias, quando o próximo aviso é processado.",
      ]),
      ("Relatórios de travamento (diagnósticos)", [
        "No Windows, no iPhone e no Android, se o app fechar sozinho, travar, ficar sem memória ou demorar demais para carregar uma música, ele envia um relatório para a gente corrigir o problema.",
        "O relatório tem: o tipo do problema, mensagens técnicas e trechos do código do app (com nomes de músicas, arquivos, endereços e e-mails removidos no celular e de novo no servidor), as etapas do carregamento com tempos e memória, o modelo do celular, a versão do sistema e a versão do app.",
        "No Mac, o envio vem desligado. Em Ajustes → Desempenho → Enviar diagnósticos, você pode compartilhar códigos de falhas e registros de importações ou carregamentos interrompidos, inclusive se o app foi fechado à força. Os registros incluem tempos, uso de memória, quantidade de decks tocando, atrasos no áudio, modelo do Mac e versões do app e do sistema. Não incluem nomes de músicas, arquivos ou dados da conta. O Mac mantém até 20 relatórios locais e apaga os que passaram de sete dias quando você usa o app. Ativar o envio não compartilha relatórios anteriores.",
        "Ele usa um número aleatório desta instalação, que o servidor guarda só de forma cifrada (hash). Esse número não é ligado à sua conta nem ao aparelho conectado.",
        "Para desligar: Ajustes → Desempenho → Enviar diagnósticos. Desligado, nada é enviado e os relatórios que esperavam envio são apagados.",
        "Os relatórios são apagados automaticamente depois de 90 dias. Depois disso fica só a contagem de quantas vezes cada tipo de problema aconteceu, sem o número da instalação.",
      ]),
      ("Estatísticas de desempenho", [
        "O app envia um pequeno resumo por sessão de uso: modelo do aparelho, versão do sistema, versão do app e números como tempo dos quadros, falhas de áudio e uso de memória. Nunca nomes de músicas, arquivos ou dados pessoais.",
        "Esse resumo só é enviado por aparelhos conectados à nuvem, mas não guarda qual aparelho nem qual conta enviou.",
        "Para desligar: no celular ou no Windows, Ajustes → Desempenho → Compartilhar dados de desempenho; no Mac, Ajustes → Desempenho → Compartilhar estatísticas de desempenho.",
        "Hoje esses resumos não têm prazo automático para serem apagados.",
      ]),
      ("Excluir a conta e os dados", [
        "No app: Conta → Excluir conta. Sem o app: página <a href=\"excluir-conta.html\">Excluir conta</a>.",
        "Na hora: o login com e-mail, Google e Apple deixa de funcionar, as sessões são encerradas, os aparelhos são desconectados, os códigos de notificação são apagados e o seu e-mail, nome, foto e @nome são removidos da conta.",
        "Logo em seguida, de forma automática: a biblioteca na nuvem, as playlists, os aparelhos, os compartilhamentos que você enviou e recebeu, os seus bloqueios e o registro da conta são apagados. Os arquivos de áudio que mais ninguém tem são apagados do armazenamento.",
        "O que fica: as músicas que outras pessoas já adicionaram às bibliotecas delas; os relatórios de travamento e as estatísticas de desempenho, que não são ligados à conta (por isso não conseguimos achá-los para apagar); as denúncias que você fez ou recebeu; os bloqueios que outras pessoas fizeram contra você; e os registros de aviso, até serem apagados como descrito acima. Nesses registros fica só um número interno da conta, que não leva mais a você.",
        "Os dados no seu aparelho (músicas, análises, gravações) não são apagados pela exclusão da conta. Para apagar, desinstale o app ou apague os dados dele no aparelho.",
      ]),
      ("Idade", [
        "O ChacotaMix é feito para pessoas a partir de 13 anos. Quem tem menos de 13 anos não deve criar uma conta.",
        "Adolescentes (de 13 a 17 anos) podem usar o app. Recomendamos que um pai, mãe ou responsável saiba que eles usam. Os recursos da conta (compartilhar músicas, links) funcionam do mesmo jeito para todo mundo.",
        "Não pedimos nem guardamos a idade ou a data de nascimento.",
        "Se soubermos que uma conta é de alguém com menos de 13 anos, nós a excluímos. Um pai, mãe ou responsável pode pedir a exclusão pela página <a href=\"excluir-conta.html\">Excluir conta</a> ou por: " + "o e-mail de contato do desenvolvedor, que aparece na página do ChacotaMix no Google Play e na App Store.",
      ]),
      ("Empresas que usamos", [
        "Convex (servidor e banco de dados), Cloudflare R2 (arquivos de áudio), Google e Apple (só se você entrar com eles), Google ML Kit (leitura do QR no Android, veja Câmera), Apple Push Notification service (avisos no iPhone) e o Resend (envio dos códigos de login por e-mail).",
        "Não compartilhamos dados com outras empresas para publicidade.",
      ]),
      ("O que não fazemos", [
        "Não mostramos anúncios, não usamos ID de publicidade e não vendemos dados.",
        "Este site não usa cookies, rastreamento nem fontes ou scripts de terceiros. A página Excluir conta só fala com o servidor do ChacotaMix quando você pede.",
      ]),
      ("Responsável e contato", [
        "Responsável pelos dados: " + "o desenvolvedor do ChacotaMix, indicado como desenvolvedor na página do app no Google Play e na App Store.",
        f'Para dúvidas gerais, use a página de <a href="suporte.html">suporte</a>. Ela é pública: não coloque e-mail nem dados pessoais lá.',
        "Para pedidos sobre os seus dados (acesso, correção, exclusão): " + "o e-mail de contato do desenvolvedor, que aparece na página do ChacotaMix no Google Play e na App Store.",
      ]),
    ],
    "updated": "Atualizado em 18/12/2026.",
    "support_file": "suporte.html", "privacy_file": "privacidade.html",
    "delete_link": "Excluir conta", "delete_file": "excluir-conta.html",
    "terms_link": "Termos de uso", "terms_file": "termos.html",
    "terms_title": "Termos de uso do ChacotaMix",
    "terms_body": [
      ("Quem pode usar", [
        "O ChacotaMix é para pessoas a partir de 13 anos. A conta é opcional: o app funciona sem ela.",
        "Ao usar o app ou criar uma conta, você concorda com estes termos e com a página de <a href=\"privacidade.html\">privacidade</a>.",
      ]),
      ("O que você pode enviar", [
        "Com uma conta, você pode guardar músicas na nuvem e enviar músicas para outras pessoas, por @nome, e-mail ou link.",
        "Você é responsável pelo que envia. Só envie músicas que você tem o direito de compartilhar.",
      ]),
      ("O que é proibido", [
        "Nudez, pornografia ou qualquer conteúdo sexual explícito.",
        "Qualquer conteúdo que sexualize ou ponha em risco menores de idade. Isso é denunciado às autoridades quando a lei exige.",
        "Violência gráfica ou conteúdo que incentive violência, automutilação ou terrorismo.",
        "Ódio, assédio, ameaças ou bullying contra qualquer pessoa ou grupo.",
        "Conteúdo ilegal, golpes, spam ou arquivos maliciosos.",
        "Usar o compartilhamento para perseguir ou importunar alguém.",
      ]),
      ("Denúncias e medidas", [
        "Ao receber uma música, você pode denunciá-la e bloquear quem enviou. Denúncias sobre menores e conteúdo sexual são tratadas com prioridade.",
        "Podemos pausar links, remover conteúdo e encerrar contas que violem estes termos, com ou sem aviso.",
      ]),
      ("Sem garantias", [
        "O app é oferecido como está. Faça cópia das suas músicas: não garantimos que a nuvem nunca falhe.",
      ]),
      ("Contato", [
        "Dúvidas gerais: página de <a href=\"suporte.html\">suporte</a> (pública). Pedidos privados: o e-mail de contato do desenvolvedor, que aparece na página do ChacotaMix no Google Play e na App Store.",
      ]),
    ],
    "terms_updated": "Atualizado em 17/12/2026.",
    "delete_title": "Excluir a conta do ChacotaMix",
    "delete_intro": [
      "Aqui você pede a exclusão da sua conta do ChacotaMix e dos dados dela, no app ou por esta página, sem o app.",
      "Se você usa o app sem conta, não há conta para excluir: as suas músicas ficam só no aparelho.",
    ],
    "delete_app_h": "No app",
    "delete_app": [
      ("No iPhone ou no Android", [
        "Abra o ChacotaMix e toque no ícone de pessoa no alto da tela (<b>Conta</b>). Também dá para ir na aba <b>NUVEM</b> e tocar em <b>Conta</b>.",
        "Toque em <b>Excluir conta</b>.",
        "Na confirmação, toque em <b>Excluir conta</b> de novo.",
      ]),
      ("No Mac", [
        "Abra o ChacotaMix e vá em <b>Ajustes…</b> (⌘ vírgula) → <b>Conta</b>.",
        "Clique em <b>Excluir conta</b>.",
        "Na pergunta <b>Excluir sua conta?</b>, clique em <b>Excluir conta</b>.",
      ]),
    ],
    "delete_web_h": "Por esta página, sem o app",
    "delete_web_p": [
      "Entre com um código enviado para o e-mail da sua conta. Depois você vê a conta e confirma a exclusão.",
      "Entrou com o Google ou a Apple? Use o mesmo e-mail: o código entra na mesma conta. Se você usou “Ocultar meu e-mail” da Apple, use o endereço que a Apple criou (termina em privaterelay.appleid.com). " + "Se o código não chegar, exclua a conta pelo app.",
      "Se não existir conta com esse e-mail, entrar cria uma conta vazia, que você pode excluir aqui mesmo.",
    ],
    "delete_js": {
      "email": "E-mail da conta", "send": "Enviar código", "code": "Código de 6 dígitos", "enter": "Entrar",
      "sent": "Enviamos um código para {email}. Ele vale 10 minutos.", "again": "Usar outro e-mail",
      "account": "Esta é a conta que será excluída:", "name": "Nome", "handle": "Nome de usuário", "mail": "E-mail",
      "used": "Espaço usado na nuvem",
      "check": "Entendo que isso apaga a conta e os dados dela na nuvem, e que não dá para desfazer.",
      "delete": "Excluir minha conta", "cancel": "Cancelar e sair da conta",
      "done": "Pronto: a sua conta foi excluída. O login e as sessões já foram encerrados, e a biblioteca na nuvem é apagada em seguida.",
      "cancelled": "Você saiu da conta. Nada foi excluído.",
      "busy": "Aguarde…",
      "INVALID_EMAIL": "Esse e-mail não parece certo.", "RATE_LIMITED": "Muitas tentativas. Espere um pouco e tente de novo.",
      "EMAIL_NOT_CONFIGURED": "O login por e-mail ainda não está disponível.", "WRONG_CODE": "Código errado. Tentativas restantes: {n}.",
      "CODE_EXPIRED": "Código expirado. Peça um novo.", "NOT_SIGNED_IN": "A sessão expirou. Entre de novo.",
      "network": "Não foi possível falar com o servidor. Verifique a internet e tente de novo.",
      "error": "Algo deu errado: {detail}",
      "nojs": "Esta parte da página precisa de JavaScript ligado no navegador.",
    },
    "delete_what_h": "O que é apagado e o que fica",
    "delete_what": [
      "<b>Na hora:</b> o login com e-mail, Google e Apple deixa de funcionar, as sessões são encerradas, os aparelhos são desconectados, os códigos de notificação são apagados e o seu e-mail, nome, foto e @nome são removidos.",
      "<b>Logo em seguida, de forma automática:</b> a biblioteca na nuvem, as playlists, os aparelhos, os compartilhamentos enviados e recebidos, os seus bloqueios e o registro da conta. Os arquivos de áudio que mais ninguém tem são apagados do armazenamento.",
      "<b>O que fica:</b> as músicas que outras pessoas já adicionaram às bibliotecas delas; os relatórios de travamento (apagados em 90 dias) e as estatísticas de desempenho, que não são ligados à conta; as denúncias que você fez ou recebeu; os bloqueios que outras pessoas fizeram contra você; e os registros de aviso (apagados depois de 7 dias, quando o próximo aviso é processado). Nesses registros fica só um número interno, que não leva mais a você.",
      "<b>No seu aparelho:</b> as músicas, análises e gravações não são apagadas. Para apagar, desinstale o app ou apague os dados dele.",
      'Mais detalhes na página de <a href="privacidade.html">privacidade</a>.',
    ],
    "delete_other_h": "Não consegue entrar?",
    "delete_other": [
      "Se você não tem mais acesso ao e-mail da conta, peça a exclusão por: " + "o e-mail de contato do desenvolvedor, que aparece na página do ChacotaMix no Google Play e na App Store.",
      "Não peça pela página de suporte: ela é pública.",
    ],
  },
  "en": {
    "lang": "en", "dir": "en/", "other": "../", "other_label": "Português", "other_lang": "pt-BR",
    "title": "ChacotaMix: a DJ app for Mac, Windows, iPhone and Android",
    "desc": "Mix on two decks and record your sets on Mac, Windows, iPhone and Android.",
    "nav": [("#features", "Features"), ("#flx4", "DDJ-FLX4"), ("#download", "Download"), ("support.html", "Support")],
    "hero_h": "Mix music on your Mac, Windows, iPhone and Android.",
    "hero_p": "Two decks with large, easy-to-read controls. Import your tracks, sync the beats and record your set.",
    "hero_cta": "Download",
    "features_h": "Features",
    "features": [
      ("SYNC that holds the beat", "Press SYNC and both songs stay at the same tempo for the whole blend."),
      ("Big beat indicator", "A big number shows whether decks A and B are on the beat. Green means aligned."),
      ("Far view", "Turn BROWSE and the selected song fills the screen, with BPM, key and length, readable from across the room."),
      ("Controller mode", "With a controller plugged in, the on-screen mixer hides and the decks and waveforms get bigger."),
      ("Auto-gain", "Songs play at the same loudness: no track blasting while the next one disappears."),
      ("Vocal lane", "A strip shows where the singing is, so you don't stack two vocals in a mix."),
      ("Managed library", "On Mac and Windows, imported songs are copied into the app's own library. Delete or move the original and the song still plays."),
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
      "On Windows, use the mouse and keyboard. This version does not yet support the DDJ-FLX4.",
      "On supported devices, plug the DDJ-FLX4 in over USB and go: decks, mixer, pads, BROWSE and LOAD work right away.",
      "On the Mac the mix plays through the FLX4 and you pre-listen on headphones (CUE). You can also play through a Bluetooth speaker and use the FLX4 for headphones only.",
      "On Android, plug the DDJ-FLX4 in over USB to control the decks and cue on headphones while the mix plays on the speakers.",
    ],
    "dl_h": "Download",
    "win_btn": "Download for Windows",
    "win_h": "First time on Windows",
    "win_note": [
      "Open the .exe installer and check that the publisher is <b>SOLUCOES RODRIGO RODRIGUES Ltda</b>.",
      "Select <b>Install</b> and open ChacotaMix from the Start menu.",
      "Use <kbd>Ctrl + O</kbd> to import music. On the decks screen, <kbd>A</kbd> and <kbd>B</kbd> play or pause each deck.",
      "This version uses a mouse and keyboard and exports WAV files. DDJ-FLX4 control and vocal detection are not yet available on Windows.",
    ],
    "dl_mac": "Mac", "dl_mac_req": "macOS 14 or later",
    "dl_soon": "Coming soon", "dl_button": "Download for Mac", "dl_version": "Version",
    "dl_iphone": "iPhone", "dl_iphone_btn": "Open in the App Store",
    "dl_android": "Android", "dl_android_txt": "Coming soon to Google Play.",
    "dl_note_h": "First time on the Mac",
    "dl_note": [
      "Open the .dmg file and drag ChacotaMix into Applications.",
      "The first time, the Mac asks whether to open an app downloaded from the internet: click <b>Open</b>.",
    ],
    "dl_checksum": "Checksum (SHA-256)",
    "dl_all": "All versions",
    "support_link": "Support", "privacy_link": "Privacy",
    "footer": "ChacotaMix. No ads, no cookies, no tracking on this site.",
    "support_title": "Support",
    "support_body": [
      "Need help, found a problem or want to ask for a feature? Open a request on GitHub:",
      f'<a class="btn" href="{REPO}/issues">Open a support request</a>',
      "Say which device you use (Mac, Windows, iPhone or Android), the app version and what happened.",
      "Don't put your email, passwords or other personal data in the request: it is public.",
      'To delete your account and its data, see <a href="delete-account.html">Delete account</a>. About your data, see <a href="privacy.html">Privacy</a>.',
    ],
    "privacy_title": "Privacy",
    "privacy_body": [
      ("Summary", [
        "You can use ChacotaMix without an account. Without one, your songs and library stay on your device only.",
        "We show no ads, use no advertising ID and sell no data.",
        "You can delete your account in the app or on the <a href=\"delete-account.html\">Delete account</a> page, without the app.",
      ]),
      ("What stays on your device only", [
        "Your songs, their analysis (BPM, key, waveforms, CUE points), playlists, recordings and settings are kept on the device.",
        "Song analysis, including vocal detection (the vocal lane), runs on the device itself. Audio is not uploaded for it.",
        "On Mac and Windows, imported songs are copied into the app's folder.",
      ]),
      ("Account (optional)", [
        "To sign in you use an email code, Google or Apple.",
        "We keep your email address (once it is verified), your display name and your username (@handle). You can change both in the app.",
        "If you sign in with Google, we also keep the name and profile photo link Google sends. If you sign in with Apple, we keep the name Apple sends on the first sign-in. With “Hide My Email”, we keep the address Apple creates for the app.",
        "For each device connected to the account we keep its type (Mac, Windows, iPhone or Android), the computer's name on a Mac, and when it was last used. The device's access key is stored only in hashed form.",
        "People who share songs with you, or who look up your exact @handle or exact email to share with you, see your display name and @handle. Your email is never shown to other people.",
      ]),
      ("Library and songs in the cloud (with an account)", [
        "With an account, your library (titles, artists, file names, length, analysis, CUE points, notes and playlists) is kept in our database at Convex so it shows up on your other devices.",
        "Audio files you upload to the cloud are stored in Cloudflare R2. The same file is stored only once, even if more than one person has that song.",
        "Everything is sent over an encrypted connection (HTTPS).",
      ]),
      ("Sharing songs", [
        "When you share a song with a person, they receive the file, that song's analysis, your message (if you write one) and your display name and @handle.",
        "With a share link, anyone who opens it sees a page with the title, artist, BPM, who sent it and the message. A link lasts 7 days (you can choose up to 30) and works for up to 20 people. You can cancel a share in the app.",
        "Anyone who already added the song to their library keeps it, even if you cancel the share or delete your account.",
        "If you report a song you received, we keep the report (who reported, the shared song and the reason) for review.",
      ]),
      ("Camera", [
        "On the phone, the camera is used only to read the QR code that connects the phone to the computer. The image is read on the device and is not stored or sent. You can also type the code.",
        "On Android, reading the QR code uses Google ML Kit, which runs on the device. According to Google, ML Kit sends Google diagnostic and usage data over an encrypted connection (HTTPS): device information (manufacturer, model, OS version), app information (package name and version), a per-installation identifier that Google says is not meant to identify you or the device, and performance metrics, configuration and error codes. Google says it does not transfer this data to third parties. The camera image is not on that list. Source: Google's “ML Kit data disclosure” page. On iPhone, QR reading uses Apple's own reader (Vision), not ML Kit. " + "The app only starts the QR reader when you open the pairing screen.",
      ]),
      ("Microphone", [
        "Mac only: the app uses the microphone when you measure a Bluetooth speaker's delay, for a few seconds. Nothing is recorded or sent. The phone app does not use the microphone.",
      ]),
      ("Notifications", [
        "The “someone shared a song with you” notice can be turned off in Settings → Account → “Notify me when someone shares a song with me”.",
        "On Android, the app itself asks our server from time to time whether a new song arrived, and shows the notice on the phone. We don't use Google's notification service.",
        "On iPhone, notices come through Apple's notification service. For that we keep the device's notification token and the notice's language. On the Mac, the app shows the notice while it is open.",
        "The notification token is deleted when you sign out on that device or delete the account.",
        "We keep a record of each notice (to whom, from whom, its title and text). It is deleted automatically after 7 days, when the next notice is processed.",
      ]),
      ("Crash reports (diagnostics)", [
        "On Windows, iPhone and Android, if the app crashes, freezes, runs out of memory or takes too long to load a song, it sends a report so we can fix the problem.",
        "A report has: the kind of problem, technical messages and pieces of the app's code (with song names, file names, addresses and emails removed on the phone and again on the server), the loading steps with times and memory, the phone model, the system version and the app version.",
        "On Mac, sharing is off by default. Under Settings → Performance → Send diagnostics, you can share crash codes and records of interrupted imports and deck loads, including force quits. Records include timing, memory use, the number of decks playing, audio delays, Mac model, and app and system versions. They contain no song names, files or account details. Your Mac keeps up to 20 local reports and removes those older than seven days when you use the app. Turning on sharing leaves earlier reports on your Mac.",
        "It uses a random number for this installation, which the server stores only in hashed form. That number is not linked to your account or to the connected device.",
        "To turn it off: Settings → Performance → Send diagnostics. When it is off nothing is sent, and reports waiting to be sent are deleted.",
        "Reports are deleted automatically after 90 days. After that only a count of how often each kind of problem happened is kept, without the installation number.",
      ]),
      ("Performance stats", [
        "The app sends a small summary per session: device model, system version, app version and numbers such as frame times, audio dropouts and memory use. Never song titles, file names or anything personal.",
        "Only devices connected to the cloud send it, but it does not record which device or account sent it.",
        "To turn it off: on the phone or on Windows, Settings → Performance → Share performance stats; on the Mac, Settings → Performance → Share performance stats.",
        "Today these summaries have no automatic deletion period.",
      ]),
      ("Deleting your account and data", [
        "In the app: Account → Delete account. Without the app: the <a href=\"delete-account.html\">Delete account</a> page.",
        "Right away: signing in with email, Google and Apple stops working, sessions end, devices are disconnected, notification tokens are deleted, and your email, name, photo and @handle are removed from the account.",
        "Right after, automatically: your cloud library, playlists, devices, the shares you sent and received, your blocks and the account record are deleted. Audio files nobody else holds are deleted from storage.",
        "What stays: songs other people already added to their libraries; crash reports and performance stats, which are not linked to the account (so we can't find them to delete them); reports you made or received; blocks other people made against you; and notice records, until they are deleted as described above. These records keep only an internal account number that no longer leads to you.",
        "Data on your device (songs, analysis, recordings) is not deleted with the account. To delete it, uninstall the app or clear its data on the device.",
      ]),
      ("Age", [
        "ChacotaMix is meant for people aged 13 and up. People under 13 should not create an account.",
        "Teens (13 to 17) can use the app. We recommend that a parent or guardian knows they use it. Account features (sharing songs, links) work the same way for everyone.",
        "We don't ask for or store your age or date of birth.",
        "If we learn that an account belongs to someone under 13, we delete it. A parent or guardian can ask for deletion on the <a href=\"delete-account.html\">Delete account</a> page or through: " + "the developer contact email shown on ChacotaMix's Google Play and App Store pages.",
      ]),
      ("Companies we use", [
        "Convex (server and database), Cloudflare R2 (audio files), Google and Apple (only if you sign in with them), Google ML Kit (QR reading on Android, see Camera), Apple Push Notification service (iPhone notices) and Resend (sends the sign-in codes by email).",
        "We don't share data with other companies for advertising.",
      ]),
      ("What we don't do", [
        "We show no ads, use no advertising ID and sell no data.",
        "This site uses no cookies, no tracking and no third-party fonts or scripts. The Delete account page talks to the ChacotaMix server only when you ask it to.",
      ]),
      ("Controller and contact", [
        "Responsible for the data: " + "the ChacotaMix developer, named as the developer on the app's Google Play and App Store pages.",
        'For general questions, use the <a href="support.html">support</a> page. It is public: don\'t put your email or personal data there.',
        "For requests about your data (access, correction, deletion): " + "the developer contact email shown on ChacotaMix's Google Play and App Store pages.",
      ]),
    ],
    "updated": "Updated 2026-12-18.",
    "support_file": "support.html", "privacy_file": "privacy.html",
    "delete_link": "Delete account", "delete_file": "delete-account.html",
    "terms_link": "Terms of use", "terms_file": "terms.html",
    "terms_title": "ChacotaMix terms of use",
    "terms_body": [
      ("Who can use it", [
        "ChacotaMix is for people aged 13 and up. An account is optional: the app works without one.",
        "By using the app or creating an account, you agree to these terms and to the <a href=\"privacy.html\">privacy</a> page.",
      ]),
      ("What you can send", [
        "With an account you can keep songs in the cloud and send songs to other people, by @handle, email or link.",
        "You are responsible for what you send. Only send music you have the right to share.",
      ]),
      ("What is not allowed", [
        "Nudity, pornography or any sexually explicit content.",
        "Anything that sexualises or endangers minors. This is reported to the authorities where the law requires it.",
        "Graphic violence, or content that encourages violence, self-harm or terrorism.",
        "Hate, harassment, threats or bullying against any person or group.",
        "Illegal content, scams, spam or malicious files.",
        "Using sharing to stalk or pester someone.",
      ]),
      ("Reports and enforcement", [
        "When you receive a song, you can report it and block the sender. Reports about minors and sexual content are handled first.",
        "We may pause links, remove content and close accounts that break these terms, with or without notice.",
      ]),
      ("No warranty", [
        "The app is provided as is. Keep copies of your music: we don't promise the cloud will never fail.",
      ]),
      ("Contact", [
        "General questions: the <a href=\"support.html\">support</a> page (public). Private requests: the developer contact email shown on ChacotaMix's Google Play and App Store pages.",
      ]),
    ],
    "terms_updated": "Updated 17/12/2026.",
    "delete_title": "Delete your ChacotaMix account",
    "delete_intro": [
      "Here you can ask for your ChacotaMix account and its data to be deleted, in the app or on this page, without the app.",
      "If you use the app without an account, there is no account to delete: your songs stay on the device only.",
    ],
    "delete_app_h": "In the app",
    "delete_app": [
      ("On iPhone or Android", [
        "Open ChacotaMix and tap the person icon at the top of the screen (<b>Account</b>). You can also go to the <b>CLOUD</b> tab and tap <b>Account</b>.",
        "Tap <b>Delete account</b>.",
        "In the confirmation, tap <b>Delete account</b> again.",
      ]),
      ("On the Mac", [
        "Open ChacotaMix and go to <b>Settings…</b> (⌘ comma) → <b>Account</b>.",
        "Click <b>Delete account</b>.",
        "When it asks <b>Delete your account?</b>, click <b>Delete account</b>.",
      ]),
    ],
    "delete_web_h": "On this page, without the app",
    "delete_web_p": [
      "Sign in with a code sent to your account's email. Then you see the account and confirm the deletion.",
      "Signed in with Google or Apple? Use the same email: the code signs in to the same account. If you used Apple's “Hide My Email”, use the address Apple created (it ends in privaterelay.appleid.com). " + "If the code doesn't arrive, delete the account in the app.",
      "If there is no account with that email, signing in creates an empty one, which you can delete right here.",
    ],
    "delete_js": {
      "email": "Account email", "send": "Send code", "code": "6-digit code", "enter": "Sign in",
      "sent": "We sent a code to {email}. It is valid for 10 minutes.", "again": "Use another email",
      "account": "This is the account that will be deleted:", "name": "Name", "handle": "Username", "mail": "Email",
      "used": "Cloud storage used",
      "check": "I understand this deletes the account and its data in the cloud, and that it can't be undone.",
      "delete": "Delete my account", "cancel": "Cancel and sign out",
      "done": "Done: your account was deleted. Sign-in and sessions have ended, and the cloud library is deleted right after.",
      "cancelled": "You signed out. Nothing was deleted.",
      "busy": "Please wait…",
      "INVALID_EMAIL": "That email doesn't look right.", "RATE_LIMITED": "Too many tries. Wait a bit and try again.",
      "EMAIL_NOT_CONFIGURED": "Email sign-in isn't available yet.", "WRONG_CODE": "Wrong code. Tries left: {n}.",
      "CODE_EXPIRED": "The code expired. Ask for a new one.", "NOT_SIGNED_IN": "The session expired. Sign in again.",
      "network": "Couldn't reach the server. Check your internet connection and try again.",
      "error": "Something went wrong: {detail}",
      "nojs": "This part of the page needs JavaScript turned on in the browser.",
    },
    "delete_what_h": "What is deleted and what stays",
    "delete_what": [
      "<b>Right away:</b> signing in with email, Google and Apple stops working, sessions end, devices are disconnected, notification tokens are deleted, and your email, name, photo and @handle are removed.",
      "<b>Right after, automatically:</b> your cloud library, playlists, devices, the shares you sent and received, your blocks and the account record. Audio files nobody else holds are deleted from storage.",
      "<b>What stays:</b> songs other people already added to their libraries; crash reports (deleted after 90 days) and performance stats, which are not linked to the account; reports you made or received; blocks other people made against you; and notice records (deleted after 7 days, when the next notice is processed). These keep only an internal number that no longer leads to you.",
      "<b>On your device:</b> songs, analysis and recordings are not deleted. To delete them, uninstall the app or clear its data.",
      'More details on the <a href="privacy.html">privacy</a> page.',
    ],
    "delete_other_h": "Can't sign in?",
    "delete_other": [
      "If you no longer have access to the account's email, ask for deletion through: " + "the developer contact email shown on ChacotaMix's Google Play and App Store pages.",
      "Don't ask on the support page: it is public.",
    ],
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
.dl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.2rem}
@media (max-width:800px){.dl{grid-template-columns:1fr}}
.dl .card{display:flex;flex-direction:column;gap:.8rem}
.dl h3{font-size:1.6rem}
.meta{color:var(--muted);font-size:.95rem;overflow-wrap:anywhere}
.steps{background:var(--surface);border:2px solid var(--b);border-radius:1rem;padding:1.2rem 1.4rem;margin-top:1.6rem}
.steps ol{margin:.4rem 0 0;padding-left:1.4rem}
.steps li{margin:.4rem 0}
.prose p,.prose ul{max-width:860px}
.prose h2{margin-top:2.2rem;font-size:1.5rem}
.prose li{margin:.4rem 0}
mark.todo{background:var(--b);color:#0E1015;font-weight:800;padding:0 .3em;border-radius:.3em}
.prose h3{margin-top:1.4rem}
.prose ol li{margin:.5rem 0}
.delbox{max-width:860px;margin:1.4rem 0;display:flex;flex-direction:column;gap:1rem}
.delbox form,.delbox .acct{display:flex;flex-direction:column;gap:.8rem}
.delbox [hidden]{display:none!important}
.delbox label{font-weight:700}
.delbox input[type=email],.delbox input[type=text]{font:inherit;font-size:1.2rem;padding:.6rem .8rem;border-radius:.6rem;border:2px solid var(--border);background:var(--bg);color:var(--text);max-width:24rem}
.delbox input:focus-visible,.delbox button:focus-visible{outline:4px solid var(--b);outline-offset:3px}
.delbox .row{display:flex;gap:.8rem;flex-wrap:wrap;align-items:center}
.delbox .check{display:flex;gap:.7rem;align-items:flex-start;font-weight:400}
.delbox .check input{width:1.4rem;height:1.4rem;margin-top:.2rem;flex:none}
.delbox dl{display:grid;grid-template-columns:auto 1fr;gap:.3rem 1rem;margin:0}
.delbox dt{color:var(--muted)}
.delbox dd{margin:0;font-weight:700;word-break:break-all}
button.btn{cursor:pointer;font-family:inherit}
button.btn:disabled{opacity:.5;cursor:default}
.btn.danger{background:#FF6B6B;color:#0E1015}
.btn.sec{background:var(--raised);color:var(--text);border:2px solid var(--border)}
.delbox .err,.err{color:#FFB4B4;font-weight:700;margin:0}
.err:empty{display:none}
.delbox .ok{color:var(--ok);font-weight:700;font-size:1.2rem;margin:0}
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


# The web deletion flow (delete-account.html / excluir-conta.html). Same backend functions as the apps:
# signin:startEmailSignIn → signin:completeEmailSignIn (Convex Auth session), users:me, users:deleteAccount
# (token "" + Authorization: Bearer = the signed-in account, backend/convex/auth.ts checkToken). Tokens live only in
# memory. ?backend=<loopback URL> is honoured only when the page itself is served from loopback (local tests).
DEL_JS = r"""
(function(){
  var box=document.getElementById('del'); if(!box) return;
  var M=JSON.parse(box.getAttribute('data-msgs')), lang=box.getAttribute('data-lang'), base=box.getAttribute('data-convex');
  var loop=/^http:\/\/(127\.0\.0\.1|localhost)(:\d+)?$/;
  try{var o=new URLSearchParams(location.search).get('backend');
    if(o&&loop.test(o)&&/^(127\.0\.0\.1|localhost)$/.test(location.hostname)) base=o;}catch(e){}
  var S={email:null,access:null,refresh:null};
  function $(id){return document.getElementById(id)}
  function show(id){['del-email','del-code','del-acct','del-done'].forEach(function(x){$(x).hidden=(x!==id)})}
  function err(t){$('del-err').textContent=t||''}
  function fmt(s,v){return s.replace(/\{(\w+)\}/g,function(_,k){return v[k]==null?'':v[k]})}
  function call(kind,path,args){
    var h={'content-type':'application/json'}; if(S.access) h.authorization='Bearer '+S.access;
    return fetch(base+'/api/'+kind,{method:'POST',headers:h,credentials:'omit',referrerPolicy:'no-referrer',
      body:JSON.stringify({path:path,args:args,format:'json'})})
      .then(function(r){return r.json()},function(){throw {net:true}})
      .then(function(j){if(j.status!=='success') throw {msg:String(j.errorMessage||'error')}; return j.value});
  }
  function fail(e){
    if(e&&e.net) return err(M.network);
    var m=(e&&e.msg)||String(e);
    if(/NOT_SIGNED_IN/.test(m)){S.access=S.refresh=null;show('del-email');return err(M.NOT_SIGNED_IN)}
    err(fmt(M.error,{detail:m.split('\n')[0].slice(0,200)}));
  }
  function busy(b,on){b.disabled=on;b.setAttribute('aria-busy',on?'true':'false');
    if(on){b.setAttribute('data-l',b.textContent);b.textContent=M.busy}else if(b.getAttribute('data-l')){b.textContent=b.getAttribute('data-l')}}
  function size(n){if(!n) return '0 MB'; var u=['B','KB','MB','GB'],i=0; while(n>=1000&&i<3){n/=1000;i++} return n.toFixed(i?1:0).replace('.',lang==='en'?'.':',')+' '+u[i]}
  function refresh(){ // the access token lives 5 minutes: get a fresh one before deleting
    if(!S.refresh) return Promise.resolve();
    var a=S.access; S.access=null;
    return call('mutation','signin:refreshSession',{refreshToken:S.refresh}).then(function(r){
      if(r&&r.kind==='rotated'&&r.tokens){S.access=r.tokens.accessToken;S.refresh=r.tokens.refreshToken}
      else{S.access=S.refresh=null;throw {msg:'NOT_SIGNED_IN'}}
    },function(e){S.access=a;throw e});
  }
  $('del-email').addEventListener('submit',function(ev){
    ev.preventDefault(); err(); var b=this.querySelector('button'); var e=$('del-email-in').value.trim(); busy(b,true);
    call('mutation','signin:startEmailSignIn',{email:e,locale:lang}).then(function(r){
      if(!r.ok) return err(M[r.error]||fmt(M.error,{detail:r.error}));
      S.email=e; $('del-sent').textContent=fmt(M.sent,{email:e}); $('del-code-in').value=''; show('del-code'); $('del-code-in').focus();
    }).catch(fail).then(function(){busy(b,false)});
  });
  $('del-code').addEventListener('submit',function(ev){
    ev.preventDefault(); err(); var b=this.querySelector('button'); busy(b,true);
    call('mutation','signin:completeEmailSignIn',{email:S.email,code:$('del-code-in').value}).then(function(r){
      if(r.status!=='complete'){var u=(r.userError||{}); return err(fmt(M[u.error]||M.error,{n:u.attemptsLeft,detail:u.error}))}
      S.access=r.tokens.accessToken; S.refresh=r.tokens.refreshToken;
      return call('query','users:me',{}).then(function(me){
        if(!me) throw {msg:'NOT_SIGNED_IN'};
        $('del-name').textContent=me.displayName||'—'; $('del-handle').textContent='@'+me.handle;
        $('del-mail').textContent=me.email||'—'; $('del-used').textContent=size(me.usedBytes);
        $('del-check').checked=false; $('del-go').disabled=true; show('del-acct'); $('del-check').focus();
      });
    }).catch(fail).then(function(){busy(b,false)});
  });
  $('del-again').addEventListener('click',function(){err();show('del-email');$('del-email-in').focus()});
  $('del-check').addEventListener('change',function(){$('del-go').disabled=!this.checked});
  $('del-go').addEventListener('click',function(){
    if(!$('del-check').checked) return; var b=this; err(); busy(b,true);
    refresh().then(function(){return call('mutation','users:deleteAccount',{token:'',confirm:'DELETE'})}).then(function(){
      S={email:null,access:null,refresh:null}; $('del-done').textContent=M.done; show('del-done'); $('del-done').focus();
    }).catch(fail).then(function(){busy(b,false);$('del-go').disabled=!$('del-check').checked});
  });
  $('del-cancel').addEventListener('click',function(){
    var b=this; err(); busy(b,true);
    refresh().then(function(){return call('mutation','users:signOutDevice',{token:'',refreshToken:S.refresh})}).catch(function(){}).then(function(){
      S={email:null,access:null,refresh:null}; busy(b,false); show('del-email'); err(M.cancelled);
    });
  });
  show('del-email');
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
<p><a href="{t['support_file']}">{t['support_link']}</a><a href="{t['privacy_file']}">{t['privacy_link']}</a><a href="{t['delete_file']}">{t['delete_link']}</a><a href="{t['terms_file']}">{t['terms_link']}</a><a href="{REPO}/releases">{t['dl_all']}</a></p>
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
  manifest = ROOT / "releases.json"
  win = json.loads(manifest.read_text()).get("windows") if manifest.exists() else None
  win_card = win_steps = ""
  if win:
    url = html.escape(win["url"], quote=True)
    win_card = f"""<div class="card" id="windows-dl">
<h3>Windows</h3>
<a class="btn" id="windows-btn" href="{url}">{t['win_btn']}</a>
<div class="meta">{t['dl_version']} {html.escape(win['version'])} · {html.escape(win['date'])}</div>
<div class="meta">{t['dl_checksum']}: {html.escape(win['sha256'])}</div>
<div class="meta">Windows 10 / 11 · x64 · <a href="{REPO}/releases">{t['dl_all']}</a></div>
</div>"""
    instructions = "".join(f"<li>{n}</li>" for n in t["win_note"])
    win_steps = f"""<div class="steps"><h3>{t['win_h']}</h3><ol>{instructions}</ol></div>"""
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
{win_card}
<div class="card"><h3>{t['dl_iphone']}</h3><a class="btn" href="{IPHONE}">{t['dl_iphone_btn']}</a></div>
<div class="card"><h3>{t['dl_android']}</h3><a class="btn off" aria-disabled="true">{t['dl_soon']}</a><div class="meta">{t['dl_android_txt']}</div></div>
</div>
{win_steps}
<div class="steps"><h3>{t['dl_note_h']}</h3><ol>{note}</ol></div>
</div></section>
</main>
""" + footer(t) + f"<script src=\"{up}site.js\"></script>\n</body></html>\n"


def page(key, kind):
  t = T[key]; depth = 1 if t["dir"] else 0
  title = t[f"{kind}_title"]
  other = T["en" if key == "pt" else "pt"][f"{kind}_file"]
  other = ("en/" + other) if key == "pt" else ("../" + other)
  script = ""
  if kind == "support":
    body = "".join(f"<p>{p}</p>" for p in t["support_body"])
  elif kind == "delete":
    up = "../" if depth else ""
    J = t["delete_js"]
    body = "".join(f"<p>{p}</p>" for p in t["delete_intro"])
    body += f"<h2>{t['delete_app_h']}</h2>" + "".join(f"<h3>{h}</h3><ol>" + "".join(f"<li>{li}</li>" for li in steps) + "</ol>" for h, steps in t["delete_app"])
    body += f"<h2>{t['delete_web_h']}</h2>" + "".join(f"<p>{p}</p>" for p in t["delete_web_p"])
    body += f"""<div class="card delbox" id="del" data-convex="{CONVEX}" data-lang="{t['lang']}" data-msgs="{html.escape(json.dumps(J, ensure_ascii=False))}">
<noscript><p class="err">{J['nojs']}</p></noscript>
<form id="del-email" hidden><label for="del-email-in">{J['email']}</label>
<input id="del-email-in" type="email" autocomplete="email" required>
<div class="row"><button class="btn" type="submit">{J['send']}</button></div></form>
<form id="del-code" hidden><p id="del-sent" role="status"></p><label for="del-code-in">{J['code']}</label>
<input id="del-code-in" type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="8" required>
<div class="row"><button class="btn" type="submit">{J['enter']}</button><button class="btn sec" type="button" id="del-again">{J['again']}</button></div></form>
<div class="acct" id="del-acct" hidden><p>{J['account']}</p>
<dl><dt>{J['name']}</dt><dd id="del-name"></dd><dt>{J['handle']}</dt><dd id="del-handle"></dd><dt>{J['mail']}</dt><dd id="del-mail"></dd><dt>{J['used']}</dt><dd id="del-used"></dd></dl>
<label class="check"><input type="checkbox" id="del-check"><span>{J['check']}</span></label>
<div class="row"><button class="btn danger" type="button" id="del-go" disabled>{J['delete']}</button><button class="btn sec" type="button" id="del-cancel">{J['cancel']}</button></div></div>
<p class="ok" id="del-done" role="status" tabindex="-1" hidden></p>
<p class="err" id="del-err" role="alert"></p>
</div>"""
    body += f"<h2>{t['delete_what_h']}</h2><ul>" + "".join(f"<li>{li}</li>" for li in t["delete_what"]) + "</ul>"
    body += f"<h2>{t['delete_other_h']}</h2>" + "".join(f"<p>{p}</p>" for p in t["delete_other"])
    script = f'<script src="{up}delete-account.js"></script>\n'
  elif kind == "terms":
    body = "".join(f"<h2>{h}</h2><ul>" + "".join(f"<li>{li}</li>" for li in items) + "</ul>" for h, items in t["terms_body"])
    body += f'<p class="note">{t["terms_updated"]}</p>'
  else:
    body = "".join(f"<h2>{h}</h2><ul>" + "".join(f"<li>{li}</li>" for li in items) + "</ul>" for h, items in t["privacy_body"])
    body += f'<p class="note">{t["updated"]}</p>'
  return head(t, f"{title} · ChacotaMix", depth) + header(t, depth, other) + f"""<main><section><div class="wrap prose">
<h1>{title}</h1>
{body}
</div></section></main>
""" + footer(t) + script + "</body></html>\n"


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
    (ROOT / t["dir"] / t["delete_file"]).write_text(page(key, "delete"))
    (ROOT / t["dir"] / t["terms_file"]).write_text(page(key, "terms"))
  (ROOT / "delete-account.js").write_text(DEL_JS.lstrip())
  rel = ROOT / "releases.json"
  if not rel.exists():
    rel.write_text('{\n  "mac": null\n}\n')
  (ROOT / ".nojekyll").write_text("")
  print("built", ROOT)


if __name__ == "__main__":
  main()
