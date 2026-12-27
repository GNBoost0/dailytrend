---
title: "E-skimming : ta carte bancaire en danger pendant les soldes"
description: "Supré, Nexi, Millet : comment les skimmers volent ta carte pendant que tu fais tes achats de fin d'année. Et comment t'en protéger."
date: "2026-12-27"
topic: "cyber"
tags: ["e-skimming", "carte bancaire", "paiement", "WebRTC", "Nexi"]
image: "/images/articles/e-skimming-ta-carte-bancaire-en-danger-pendant-les-soldes.jpg"
author: "DailyTrend"
readingTime: 8
---

32 000 cartes bancaires aspirées depuis le site officiel d'une enseigne de mode. Et les CVV, ces trois chiffres sensibles qui ne devraient jamais être stockés, partis avec. Noël vient de se terminer, les soldes d'hiver arrivent, et le e-skimming est en train de vivre sa saison haute.

Le 26 décembre 2026, The Hacker News a révélé qu'un skimmer exploitant la technologie WebRTC aurait dérobé les informations de carte de plus de 32 000 clientes et clients de Supré, la marque de mode australienne. Le même jour, on apprenait qu'une intrusion chez l'italien Nexi, l'un des plus gros processeurs de paiement d'Europe, exposait les détails de 42 000 transactions. Deux affaires. Deux continents. Un seul point commun : le moment choisi, pile quand ton portefeuille est le plus ouvert.

## Supré : le skimmer qui parlait le langage de ton navigateur

Commençons par la plus croustillante. Selon l'analyse publiée par The Hacker News le 26 décembre 2026, un script malveillant a été injecté dans le site de Supré et a fonctionné pendant environ trois semaines, entre le 1er et le 19 décembre 2026.

Le terme technique, c'est e-skimming, ou « web skimming ». Concrètement, un code malveillant s'installe sur la page de paiement d'un site e-commerce. Quand tu saisis ton numéro de carte, le script copie tout en temps réel, avant même que le paiement légitime soit finalisé. Le marchand ne voit rien. Ta banque non plus. Les informations partent directement vers un serveur contrôlé par l'attaquant.

### WebRTC : la faille parfaite pour un skimmer

Ce qui rend cette affaire techniquement intéressante, c'est l'usage de WebRTC. Selon The Hacker News, le skimmer abusait de cette API (une interface intégrée aux navigateurs, conçue à l'origine pour les appels audio et vidéo dans le navigateur, sans plugin) pour exfiltrer les informations volées.

Pourquoi ce choix ? Parce que WebRTC utilise des protocoles de communication qui ne passent pas par les requêtes HTTP classiques. Beaucoup d'outils de sécurité surveillent le trafic HTTP sortant d'un site. Le trafic WebRTC, lui, passe souvent sous les radars. C'est un tunnel discret, légitime en apparence, et difficile à distinguer d'un usage normal.

Le mode opératoire, détaillé par The Hacker News, est classique du e-skimming :

1. **Infiltration** : l'attaquant compromet le site, souvent via un credential d'un tiers (un fournisseur de script, un tag manager, un prestataire).
2. **Injection** : un script malveillant est chargé sur les pages de paiement.
3. **Capture** : le script intercepte chaque frappe dans les champs du formulaire de carte.
4. **Exfiltration** : les données partent via WebRTC vers l'infrastructure de l'attaquant.

Selon l'analyse relayée, le script visait spécifiquement les visiteurs depuis des appareils mobiles. Une précision qui en dit long sur la sophistication : sur mobile, les utilisateurs vérifient moins l'URL, cliquent plus vite, et les interfaces de paiement sont plus compactes.

## Nexi : quand le processeur de paiement lui-même est touché

La deuxième affaire est plus inquiétante pour un nerf sensible : la chaîne de paiement elle-même.

Nexi est un processeur de paiement italien. En clair, c'est l'entreprise qui, derrière les rides des e-commerçants européens, fait circuler l'argent entre ta carte et le marchand. Selon The Hacker News le 26 décembre 2026, une intrusion chez Nexi a exposé les informations de carte d'environ 42 000 transactions.

Le détail qui glace : selon la même source, des CVV ont été compromis. Le CVV, c'est ce code à trois chiffres au dos de ta carte. Normalement, il est soumis à une règle stricte : le standard de l'industrie des cartes (le PCI DSS, Payment Card Industry Data Security Standard) interdit de le stocker après autorisation d'une transaction. S'il apparaît dans une base exposée, c'est qu'un maillon de la chaîne a enfreint cette règle somewhere.

Nexi a indiqué, toujours selon The Hacker News, que l'incident concernait des transactions traitées via une plateforme spécifique, et que les banques émettrices avaient été notifiées pour surveiller et bloquer les cartes concernées. Si tu as reçu un SMS de ta banque te demandant de confirmer un achat au Portugal ou en Asie ces derniers jours, il y a peut-être un lien.

### Pourquoi c'est pire qu'un simple site e-commerce touché

Un site marchand piraté, c'est grave. Un processeur de paiement touché, c'est une rupture de la chaîne de confiance. Voici pourquoi :

| Critère | Site e-commerce touché | Processeur de paiement touché |
|---|---|---|
| Volume | Clients de ce marchand | Transactions de dizaines de marchands |
| Données exposées | Ce que le client saisit | Ce qui transite dans la chaîne |
| CVV | Rarement présent | Potentiellement présent |
| Détection | Souvent par un chercheur externe | Parfois des semaines après |

Un attaquant qui touche un processeur ne vole pas une vitrine. Il touche le couloir derrière toutes les vitrines.

## Le trio de la fin d'année : Millet, Maileva, Supré

Ce n'est pas fini. En France aussi, la période a été chargée. Selon Fuites Infos le 27 décembre 2026, l'enseigne Millet, spécialiste de l'outdoor, a confirmé un incident de sécurité chez son partenaire Yotpo, un prestataire de solutions marketing. Des informations de clients ont été exposées.

Le même jour, French Breaches rapportait une exposition d'informations personnelles chez Maileva, un service de dématérialisation de courrier du groupe Novencia. Selon French Breaches, l'incident a été signalé le 26 décembre 2026.

Trois enseignes de consommation. Trois prestataires tiers. Trois incidents en quelques jours. Ce n'est pas une coïncidence : c'est la saison des achats. Les cybercriminels savent que le volume de transactions explose entre Black Friday et les soldes de janvier, et que les équipes IT sont en congés.

Le schéma est d'ailleurs documenté : l'incident Yotpo-Millet rappelle la logique des attaques par chaîne d'approvisionnement logicielle, où l'attaquant compromet un fournisseur pour toucher plusieurs clients en une seule opération. Un angle que nous avions déjà exploré quand [Ivanti a provoqué une panne volontaire pour couper l'accès à Microsoft 365](/cyber/ivanti-tombe-en-panne-volontaire-lia-aide-maintenant-a-cambrioler-microsoft-365) : les prestataires sont devenus les portes d'entrée préférées.

## L'autre menace de la semaine : la faille AirDrop d'iOS

Restons dans les choses inquiétantes mais changeons de terrain. Selon The Hacker News le 25 décembre 2026, des chercheurs en sécurité ont identifié une faille liée aux certificats dans iOS qui permettrait à un attaquant proche, physiquement proche, de forcer un iPhone à ouvrir un PDF via AirDrop. Sans que la personne touche son écran.

AirDrop, rappelons-le, c'est le système de partage de fichiers entre appareils Apple. Il fonctionne via une combinaison de Bluetooth et de Wi-Fi direct. Selon la recherche relayée par The Hacker News, la faille exploite un problème de validation de certificats dans le protocole, permettant d'initier un transfert qui s'ouvre automatiquement.

Le scénario d'attaque est limité — l'attaquant doit être à portée radio, et l'exploit ouvre un PDF, ce qui en soi n'est pas catastrophique. Mais un PDF malveillant peut combiner des vulnérabilités de lecture pour déclencher des actions plus graves. Et surtout, ça touche un réflexe de sécurité que beaucoup pensent acquis : « je ne clique sur rien de suspect ».

## Les protections qui marchent vraiment

Face à cette accumulation, que faire ? Voici les protections concrètes, par ordre de simplicité :

### Pour tes achats en ligne

- **Active l'authentification 3-D Secure** (le « Strong Customer Authentication » européen). En Europe, ta banque doit te demander une validation via son appli. Un numéro de carte volé sans cette couche est beaucoup moins utile pour l'attaquant.
- **Utilise une carte virtuelle**. La plupart des banques françaises (Revolut, N26, plusieurs banques traditionnelles) permettent de générer une carte à usage unique ou plafonnée pour un marchand. Si elle est compromise, le dommage est nul.
- **Paie via Apple Pay ou Google Pay** quand c'est proposé. Ton vrai numéro de carte n'est jamais transmis au marchand, mais un jeton spécifique à la transaction.
- **Méfiance sur mobile**. Le skimmer de Supré ciblait justement les visiteurs mobiles.

### Pour ton iPhone

- **Désactive AirDrop pour « Tout le monde »**. Réglages > Général > AirDrop > Contacts uniquement. Ça neutralise le scénario décrit par les chercheurs.
- **Installe la dernière mise à jour iOS** dès qu'elle sort. La faille a été identifiée par des chercheurs et relayée publiquement : Apple travaille forcément sur un correctif, s'il n'est pas déjà déployé.

### Un réflexe bancaire

Le plus efficace reste le plus simple : active les notifications de transaction en temps réel dans ton appli bancaire. Les 42 000 transactions exposées chez Nexi ont été signalées aux banques émettrices, selon The Hacker News. Ta banque surveille. Toi aussi, tu devrais.

## Ce que cette semaine nous dit sur 2027

Il y a un motif structurel dans ces incidents, et il ne va pas disparaître en 2027. Selon le flux d'actualités relayé par The Hacker News cette semaine, on peut identifier trois tendances convergentes :

| Tendance | Illustration cette semaine | Ce que ça implique |
|---|---|---|
| Attaques des prestataires | Yotpo (Millet), Maileva (Novencia) | Un fournisseur = des dizaines de victimes finales |
| Abus de fonctions légitimes | WebRTC détourné par le skimmer Supré | Les défenses classiques ne voient rien passer |
| Timing calendaire | Incidents concentrés fin décembre | Les équipes réduites = fenêtre d'opportunité |

L'usage de WebRTC par un skimmer est particulièrement révélateur. Ce n'est pas une faille zero-day spectaculaire, c'est une fonctionnalité normale du navigateur utilisée pour cacher un flux de données. Les défenses qui ne surveillent que le trafic HTTP classique passent à côté. Et ce genre de contournement discret est exactement le type de menace qui demande des outils d'analyse comportementale, pas juste des règles statiques.

C'est aussi une leçon que d'autres affaires récentes confirment. Quand [l'IA d'Anthropic a identifié 21 337 bugs que personne ne détectait](/cyber/anthropic-une-ia-a-trouve-21-337-bugs-que-personne-ne-voyait), c'était la même idée : les vulnérabilités invisibles aux yeux humains et aux outils classiques existent en masse. Le skimmer de Supré en est l'illustration malveillante.

## Une question d'argent, pas de gloire

Dernier point, et il est politique au sens économique du terme. Le e-skimming est une criminalité industrielle. Les cartes volées sont revendues sur des marketplaces clandestines, parfois à quelques euros l'unité pour des cartes européennes avec CVV. Les skimmers sont loués, déployés, maintenus par des groupes organisés qui traitent ça comme un business.

La réponse publique s'organise, lentement. On a vu fin décembre 2025 [l'opération INTERPOL qui a ciblé 5 760 suspects](/cyber/interpol-frappe-un-grand-coup-5-760-suspects-dans-le-viseur) dans la cybercriminalité financière. Ces opérations existent. Mais elles sont réactives.

Toi, tu ne peux pas démanteler un réseau criminel. Tu peux en revanche rendre ta carte inutilisable une fois volée : carte virtuelle, paiement tokenisé, notifications en temps réel. Trois réglages. Dix minutes. Et les 42 000 transactions de Nexi ne seront plus qu'une actu qui concerne les autres.

## Sources

- [WebRTC Skimmer May Have Stolen 32,000+ Supré Customers' Credit Card Data](https://thehackernews.com/2026/12/webrtc-skimmer-may-have-stolen-32000.html) — The Hacker News, 26 décembre 2026
- [Nexi Breach Exposes Card Data From About 42,000 Transactions, Including Some CVVs](https://thehackernews.com/2026/12/nexi-breach-exposes-card-data-from.html) — The Hacker News, 26 décembre 2026
- [iOS Certificate Flaw Could Let Nearby Attackers Force iPhones to Open AirDrop PDFs Without a Tap](https://thehackernews.com/2026/12/researchers-exploit-ios-certificate.html) — The Hacker News, 25 décembre 2026
- [Millet : fuite de données de clients chez son partenaire Yotpo](https://news.google.com/rss/articles/CBMiXEFVX3lxTE5oSlg3MUdtRjA3MXZvZ0VmTnI5T0dRUjhZSTlUdjNBdC1YN09JcndxZnl5TkhBLWN2R1RRRno5Wk9HRmJ4R3NneFo4WEx1OVNFNzFsa29xY0xXdFhq?oc=5) — Fuites Infos via Google News, 27 décembre 2026
- [Novencia : des données personnelles exposées chez Maileva](https://news.google.com/rss/articles/CBMisAFBVV95cUxNeFFNWDNSWm1BQ21VX25yVjlBaHR3NFVlVmpQQkpkRzE5UUY1T2xhR0tOMWpYbjktcnZjckJuTHFtWXc4VXFJR09ucWhOTXJid3ZMZnl6TTM1SU1IZ1g5QzdwYnVRR1VKR0o5c2lNTmNRb21zTzdiSnFUNWp1TTNKM2FQc1BzeUVnNmtyOTI1NUkxdTdDY2IwMjQ4QV9sV0U2NU1Iak5Oa2xyeWhMcUhuNA?oc=5) — French Breaches via Google News, 26 décembre 2026