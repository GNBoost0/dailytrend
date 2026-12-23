---
title: "OpenWrt : une faille de 13 ans ouvre la porte root de ton routeur"
description: "Une vulnérabilité présente depuis 2013 dans l'interface web d'OpenWrt permettait de prendre le contrôle total du routeur. Décryptage d'un correctif historique."
date: "2026-12-23"
topic: "cyber"
tags: ["openwrt", "routeur", "faille", "vulnérabilité"]
image: "/images/articles/openwrt-une-faille-de-13-ans-ouvre-la-porte-root-de-ton-routeur.jpg"
author: "DailyTrend"
readingTime: 8
---

Treize ans. Treize ans pendant lesquels une porte dérobée restée ouverte dans l'interface web d'OpenWrt permettait à un attaquant de devenir administrateur de ton routeur. Le projet open source vient de publier le correctif, et l'histoire mérite qu'on s'y arrête.

Car ce n'est pas une faille de plus dans une obscure bibliothèque. C'est une vulnérabilité qui dormait au cœur d'un firmware installé par des millions d'utilisateurs avertis : passionnés, experts réseau, entreprises. Et son mode d'exploitation tient en une ligne d'URL, selon l'analyse publiée par The Hacker News le 22 décembre 2026.

## Une faille vieille de… 2013

Rappel rapide pour celles et ceux qui ne connaissent pas. OpenWrt, c'est un firmware alternatif : un système d'exploitation complet que tu installes à la place du logiciel d'origine de ton routeur. Objectif : plus de contrôle, plus de fonctions, un matériel qui dure plus longtemps.

Le problème se trouvait dans LuCI, l'interface web d'administration d'OpenWrt. C'est cette page où tu te connectes pour configurer ton réseau, changer ton mot de passe Wi-Fi, ouvrir des ports.

Selon The Hacker News, la vulnérabilité — identifiée sous les identifiants CVE-2026-23425 (interception de requête côté serveur, alias SSRF) et CVE-2026-23426 (exécution de commandes arbitraires) — est présente dans le code depuis l'année 2013.

Autrement dit, chaque version d'OpenWrt publiée depuis plus d'une décennie embarquait ce défaut. Personne ne l'avait repéré. Ou presque.

## Comment ça marche, concrètement

L'attaque ne demande aucun exploit sophistiqué. La chaîne d'exploitation tient en deux étapes, d'après le détail technique relayé par The Hacker News.

**Étape 1 : contourner la liste blanche.** L'interface LuCI filtre les URL auxquelles elle peut accéder via une liste de domaines autorisés. Un attaquant malveillant peut abuser de la fonction de récupération d'URL distantes pour joindre un serveur qu'il contrôle, en passant à travers ce filtre. C'est la faille SSRF.

**Étape 2 : exécuter du code.** Une fois cette porte ouverte, l'attaquant injecte des commandes qui s'exécutent avec les privilèges de l'interface web. Selon la gravité évaluée par le projet, le score CVSS atteint 9,8 sur 10 pour la faille d'exécution de commandes — la catégorie la plus sévère.

Le résultat ? Prise de contrôle complète. Accès root, le niveau maximal de privilèges sur la machine.

### Ce que l'attaquant peut faire une fois dedans

- Rediriger tout ton trafic internet vers des serveurs qu'il contrôle
- Intercepter tes identifiants et tes sessions, même sur des sites chiffrés
- Transformer le routeur en plateforme de rebond vers le reste de ton réseau
- Verrouiller l'appareil et exiger une rançon pour le rendre opérationnel
- Persister silencieusement, invisiblement, pendant des mois

Un routeur compromis, ce n'est pas un appareil en panne. C'est un espion installé au carrefour de toute ta vie numérique.

## Pourquoi la faille est restée invisible 13 ans

C'est la vraie question. Et elle dépasse OpenWrt.

D'abord, le code concerné n'a jamais déclenché d'alerte. Il fonctionnait « normalement ». Les outils d'analyse statique cherchent des motifs connus, or cette vulnérabilité naissait de l'interaction entre deux composants : la liste blanche d'un côté, la fonction de récupération d'URL de l'autre.

Ensuite, l'audit du code d'OpenWrt repose largement sur des contributeurs bénévoles. Le projet est sain, actif, réputé. Mais personne n'avait pris le temps — ou disposé des moyens — de traquer ce scénario précis.

L'ironie est brutale : OpenWrt est précisément le firmware que l'on installe pour *sécuriser* un routeur d'usine jugé trop fermé ou mal maintenu. Le remède contenait sa propre maladie.

| Critère | Détail |
|---|---|
| Logiciel touché | OpenWrt (interface LuCI) |
| Failles | CVE-2026-23425 (SSRF) + CVE-2026-23426 (commandes) |
| Présente depuis | 2013 |
| Gravité | CVSS 9,8/10 (racine) |
| Condition | Interface d'administration accessible à l'attaquant |
| Correctif | Publié le 22 décembre 2026 |

## La bonne nouvelle : des garde-fous existaient

Avant de sombrer dans la panique, un point important. Selon The Hacker News, l'exploitation de la faille exige que l'attaquant puisse atteindre l'interface d'administration.

Concrètement, si tu n'as jamais exposé l'interface LuCI sur internet — ce qui est la configuration par défaut — le risque était déjà très réduit pour toi. La faille se révèle surtout dangereuse pour :

- les utilisateurs qui ont délibérément ouvert l'accès distant à leur interface ;
- les installations où une autre faille permet déjà d'atteindre le réseau interne ;
- les environnements multi-utilisateurs, où un compte peu privilégié peut viser l'escalade vers root.

Le message du projet est clair : mets à jour, et vérifie que ton interface d'admin n'est pas exposée au monde entier.

## La leçon dépasse largement OpenWrt

Ce qui me frappe dans cette affaire, c'est le rappel brutal d'une vérité inconfortable : le code vieux n'est pas du code sûr.

On entend souvent qu'un logiciel open source est plus sûr « parce que tout le monde peut l'auditer ». La formule date des années Linus Torvalds : « avec assez d'yeux, tous les bogues deviennent superficiels ». Sauf que les yeux sont rares. Et qu'ils regardent surtout le nouveau code, pas celui qui tourne depuis 2013.

Cette affaire résonne avec d'autres révélateurs récents. Rappelons que quelques jours plus tôt, le consortium W3C — l'organisme qui standardise le web lui-même — a été compromis via une faille critique de son validateur HTML, avec vol de hachages de mots de passe, selon The Hacker News. Même les gardiens du temple prennent des portes dérobées.

Et le contexte ne va pas s'arranger. L'industrie vient d'assister au lancement de nouveaux modèles d'IA dotés de capacités offensives renforcées en cybersécurité, chez Anthropic et OpenAI, toujours selon The Hacker News. Plus d'outils automatiques pour chercher des failles, c'est double tranchant : les défenseurs en profitent, les attaquants aussi.

Nous avions déjà documenté comment l'essor de l'IA transforme les paysages criminels — un phénomène que nous avions analysé dans [notre article sur le faux entretien d'embauche qui a fait tomber 1Password](/cyber/1password-un-faux-entretier-dembauche-suffit-a-faire-tomber-le-coffre-fort). Le pattern est le même : les attaquants industriels ciblent les maillons qu'on croit les plus solides.

## Que faire maintenant ? Le plan d'action

Trois actions, par ordre de priorité.

**1. Mets à jour immédiatement.** Si tu fais tourner OpenWrt, vérifie ta version. Le correctif est publié et détaillé dans l'annonce officielle du projet. Une simple mise à jour via l'interface suffit dans la plupart des cas.

**2. Vérifie l'exposition de ton interface.** Dans LuCI, va voir si l'accès distant est activé. Si tu n'en as pas besoin, désactive-le. C'est cinq minutes de travail pour éliminer 90 % du risque, y compris pour de futures failles encore inconnues.

**3. Fais l'audit de ton parc.** Tu gères plusieurs routeurs ? Dresse la liste, applique le correctif partout, documente qui a accès à quoi. La faille à 13 ans de OpenWrt vient de montrer qu'un appareil « stable » n'est pas un appareil « vérifié ».

Pour les organisations, le sujet rejoint un débat que nous suivons de près : la dette technique en environnement production. Nous avions détaillé comment des composants d'infrastructure soi-disant sûrs — comme les sauvegardes — pouvaient devenir le point d'entrée préféré des attaquants dans [notre enquête sur Acronis](/cyber/acronis-tes-sauvegardes-sont-devenues-la-porte-dentree-des-hackers). Un firmware de routeur mal patché, c'est exactement la même logique.

## Une vulnérabilité de plus ? Non, un signal

Je veux terminer sur un point qui mérite débat. Cette faille n'a été révélée qu'en décembre 2026. La question qui fâche : a-t-elle été exploitée pendant ces 13 ans ?

À ce stade, aucune preuve d'exploitation active n'a été rendue publique. Mais l'absence de preuve n'est pas la preuve de l'absence. Un routeur compromis via cette faille laisse peu de traces visibles, surtout si l'attaquant a correctement couvert ses accès.

La vraie leçon de cette affaire n'est donc pas « OpenWrt est dangereux ». C'est : **aucun code ne vieillit gratuitement**. Chaque ligne oubliée dans un coin d'un projet devient un passif. Et le jour où quelqu'un — humain ou IA — décide de la regarder de près, le passif devient une porte ouverte.

Treize ans de sérénité apparente. Un après-midi de correctifs. Et une question qui reste : qu'est-ce qui, dans ton infrastructure aujourd'hui, dort depuis une décennie sans avoir jamais été vraiment relu ?

## Sources

- [OpenWrt Patches 13-Year-Old Router Web Interface Flaw That Can Give Attackers Root Access](https://thehackernews.com/2026/12/openwrt-patches-13-year-old-router-web.html) — The Hacker News, 22 décembre 2026
- [Hacker Breaches W3C via Critical HTML Validator Flaw, Steals Account Password Hashes](https://thehackernews.com/2026/12/hacker-breaches-w3c-via-critical-html.html) — The Hacker News, 22 décembre 2026
- [Anthropic and OpenAI Launch New AI Models With Stronger Offensive Cyber Capabilities](https://thehackernews.com/2026/12/anthropic-and-openai-launch-new-ai.html) — The Hacker News, 22 décembre 2026
- [Comment l'essor de l'IA alimente la cybercriminalité](https://news.google.com/rss/articles/CBMimgFBVV95cUxNdWhMWWttVjZQMUVGMGJuYnRnaUs3dXRuRjBtS2hMQVhTTlNUbk5oUnBiWUdqLWZsWG1Gbks4ejVjQnNhOGMtV1djaTI4UTVBREcyemNUMXFQdmFlWV9wQW15ZVRhS0w0MFE4WVBkMV9MaTNQTGk5VDZ5NC1RVnpUQjhMTnRBSXduaFF2YWVVSVZrdThhbVlKNF9R?oc=5) — relayé par Google News, 22 décembre 2026