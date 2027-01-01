---
title: "Failles CISA : vCenter, Trellix et PaperCut dans le viseur"
description: "La CISA vient de lister 8 vulnérabilités activement exploitées. Trellix, VMware, PaperCut : découvre les failles ciblées et comment te protéger."
date: "2027-01-01"
topic: "cyber"
tags: ["CISA", "VMware", "vulnérabilités", "patch management"]
image: "/images/articles/failles-cisa-vcenter-trellix-et-papercut-dans-le-viseur.jpg"
author: "DailyTrend"
readingTime: 8
---

Bonne année. Et voilà déjà un cadeau empoisonné : la CISA, l'agence fédérale américaine en charge de la sécurité des infrastructures, vient d'ajouter **huit failles logicielles** à sa liste des vulnérabilités activement exploitées. La date du 31 décembre n'a rien d'anodin. C'est souvent le moment choisi par les attaquants pour frapper, quand les équipes IT sont en congés et que les garde-fous sont relâchés.

Le message de l'agence est simple : si tu administres un parc avec Trellix HX, VMware vCenter ou PaperCut, tu as un travail urgent à faire en ce premier jour de 2027.

## La liste noire de la CISA, mode d'emploi

Commençons par le début. La **KEV**, pour *Known Exploited Vulnerabilities Catalog*, est le catalogue des failles confirmées comme étant utilisées par des attaquants en conditions réelles. Ce n'est pas de la théorie de laboratoire. C'est du terrain, documenté, avec des preuves.

Concrètement, quand une faille entre dans ce catalogue, les agences fédérales américaines ont un délai fixe — généralement deux semaines — pour la corriger. Le secteur privé n'y est pas obligé. Mais tout le monde dans la profession considère la KEV comme la **ligne rouge absolue** : si une vulnérabilité y figure et que ton système l'héberge encore, tu es une cible en sursis.

C'est [la liste publiée le 31 décembre 2026 par The Hacker News](https://thehackernews.com/2026/12/cisa-flags-8-actively-exploited-flaws.html) que nous allons décortiquer. Huit entrées d'un coup, en pleine période de fêtes. Un calendrier rarement innocent.

## Les trois têtes d'affiche : Trellix HX, VMware vCenter, PaperCut

### Trellix HX : l'outil de protection devenu porte d'entrée

C'est le plus ironique des trois. **Trellix Endpoint Security (HX)** est un outil de détection d'intrusion censé protéger les postes de travail. Or, une faille de type élévation de privilèges affecte justement ce produit de sécurité. Un attaquant qui l'exploite pourrait obtenir des droits système étendus sur la machine surveillée.

L'ironie est brutale : l'antivirus devient l'arme du cambrioleur. Ce scénario n'est pas nouveau — on l'a déjà vu avec des solutions concurrentes ces dernières années — mais il rappelle une règle d'or : **tout logiciel est une surface d'attaque**, y compris celui censé te défendre.

### VMware vCenter : le poste de commandement du datacenter

Deuxième alerte majeure : **VMware vCenter**, la console centrale qui pilote les machines virtuelles de milliers d'entreprises. Une faille dans ce composant est potentiellement catastrophique, car compromettre vCenter revient souvent à prendre le contrôle de tout le parc virtualisé d'une organisation.

Le contexte est d'autant plus sensible que les infrastructures d'hébergement sont sous tension partout dans le monde, comme nous le racontions dans notre enquête sur les [data centers et la grogne anti-IA](/ia/data-centers-la-grogne-anti-ia-qui-gronde-devant-les-grilles). Un vCenter compromis, ce sont des centaines de serveurs éteints ou détournés d'un seul clic.

### PaperCut : l'imprimante, ce maillon faible des PME

Troisième victime : **PaperCut**, le logiciel de gestion d'impression présent dans d'innombrables écoles, mairies et PME. Les failles affectant PaperCut ont déjà fait parler d'elles par le passé. Elles permettent parfois l'exécution de code à distance, c'est-à-dire que l'attaquant fait tourner son propre programme sur ton serveur d'impression.

Une imprimante mal protégée semble anodine. C'est pourtant un serveur comme les autres, connecté au réseau interne, souvent peu surveillé. Le rêve pour un attaquant qui veut se poser discrètement.

## Le tableau de la honte

Voici les produits concernés par l'ajout de la CISA, avec le type de faille identifié :

| Produit | Type de vulnérabilité | Gravité potentielle |
|---|---|---|
| Trellix HX | Élévation de privilèges | Contrôle total du poste |
| VMware vCenter | Non spécifiée par la CISA, en attente de détails | Contrôle du parc virtualisé |
| PaperCut | Exécution de code à distance | Compromission du serveur d'impression |
| 5 autres produits | Diverses | À détailler selon les bulletins éditeurs |

Pour les cinq autres entrées, je t'invite à consulter directement le catalogue KEV sur le site de la CISA. Chaque ligne inclut un lien vers le bulletin de sécurité de l'éditeur et la date limite de correction pour les agences fédérales.

## La fin d'année a été brutale ailleurs aussi

Cette liste CISA n'est pas un cas isolé. Les dernières 72 heures de 2026 ont été particulièrement chargées côté failles critiques.

### GitHub en difficulté sur ses workflows

[Github a dû déployer un correctif urgent](https://thehackernews.com/2026/12/github-rushes-to-fix-flaw-that-could.html) sur une faille touchant ses GitHub Actions, l'outil qui automatise les builds et déploiements. Le risque : la compromission de workflows CI/CD, c'est-à-dire de la chaîne qui fabrique et distribue le logiciel. La panne temporaire des Actions a d'ailleurs perturbé des milliers de développeurs pendant la résolution.

C'est exactement le même terrain de jeu que l'affaire [Ansible Galaxy et les jetons GitHub ciblés par du code piégé](/cyber/ansible-galaxy-des-jetons-github-cibles-par-du-code-piege) que nous analysions fin décembre. L'écosystème du développement logiciel est devenu un champ de bataille prioritaire. Compromets un outil de build, et tu empoisonnes tous les programmes qui en sortent.

### ZeroTier demande de tout reconstruire

Encore plus radical : [ZeroTier, la solution de réseau virtuel, a annoncé une intrusion liée à un zero-day présumé](https://thehackernews.com/2026/12/zerotier-discloses-breach-linked-to.html). La recommandation de l'éditeur est inhabituelle par son ampleur : **recréer entièrement ses réseaux** plutôt que simplement changer des mots de passe.

Un *zero-day*, pour rappel, est une faille inconnue de l'éditeur au moment de son exploitation. Le produit est vulnérable depuis sa sortie, et personne n'avait de correctif. Quand l'outil compromis sert précisément à créer des tunnels chiffrés entre machines distantes, l'impact potentiel est énorme : qui contrôlait le tunnel voyait potentiellement passer le trafic.

### Le FBI touché, Anthropic visé

La compil' du 1er janvier de [ThreatsDay sur The Hacker News](https://thehackernews.com/2027/01/threatsday-fbi-data-breach-record.html) recense une vingtaine d'incidents majeurs, dont une fuite touchant le FBI et une attaque contre Anthropic, similaire à celle qui avait permis le vol du code de Gemini 4 chez Google — un dossier que nous avions déjà décortiqué dans notre article sur le [cambriolage du trésor d'IA de Google](/cyber/gemini-4-cambriole-google-avoue-le-vol-de-son-tresor-dia).

Le schéma se répète. Les cibles ne sont plus seulement les banques et les ministères. Ce sont désormais les laboratoires d'IA, les outils de développement, les passerelles réseau.

## Une lueur dans le brouillard : la cryptographie post-quantique

Face à cette avalanche de mauvaises nouvelles, une annonce positive mérite ton attention. [Google déploie la protection TLS post-quantique](https://thehackernews.com/2026/google-rolls-out-post-quantum-tls.html) sur les appareils Android 12 et plus récents.

Traduction : le chiffrement qui protège tes communications HTTPS sur mobile va désormais résister à un hypothétique ordinateur quantique capable de casser les algorithmes actuels. C'est le déploiement grand public le plus ambitieux à ce jour en la matière.

J'en avais parlé dans notre analyse sur [l'alerte de la NSA et de la CISA face aux chiffres cassés par l'IA](/cyber/nsa-et-cisa-sonnent-lalarme-lia-casse-nos-chiffres-secrets) : la course entre attaquants et défenseurs se joue aussi sur le terrain mathématique. Sur ce terrain précis, les défenseurs marquent un point.

## Ce que tu dois faire dès aujourd'hui

Assez de diagnostic. Voici le plan d'action, trié par urgence.

### Si tu es administrateur système

1. **Vérifie la présence des produits KEV** dans ton inventaire. Trellix HX, VMware vCenter, PaperCut en priorité.
2. **Applique les correctifs éditeurs** sans attendre. La fenêtre d'exploitation active est déjà ouverte — c'est la définition même de l'entrée dans le catalogue.
3. **Vérifie les signes de compromission passés**. Une faille corrigée aujourd'hui a pu être exploitée hier. Journaux, connexions suspectes, comptes inconnus.
4. **Si tu utilises ZeroTier**, suis la recommandation de l'éditeur et reconstruis tes réseaux, même si c'est pénible.

### Si tu es développeur

- Vérifie l'état de tes workflows GitHub Actions et de leurs jetons d'accès. Les incidents récents montrent que [les jetons GitHub sont devenus des cibles de choix](/cyber/ansible-galaxy-des-jetons-github-cibles-par-du-code-piege).
- Audite les dépendances tierces de tes projets. Les outils de supply chain de GitHub (Dependabot, advisory database) sont tes alliés.

### Si tu es un simple utilisateur

Pas de panique. Les failles de la KEV ciblent essentiellement des infrastructures d'entreprises. Mais deux réflexes restent valables :

- **Mets à jour ton smartphone Android** si tu es sous Android 12+. Tu recevras le TLS post-quantique.
- **Méfie-toi des services dont la panne te semble bizarre**. Une coupure « de maintenance » pendant les fêtes peut cacher une remédiation d'urgence, comme chez GitHub.

## Pourquoi la date du 31 décembre change tout

Il y a un pattern que les professionnels de la sécurité connaissent bien. Les attaques les plus sournoises sont lancées pendant les périodes creuses : week-ends prolongés, ponts de mai, fêtes de fin d'année.

La raison est arithmétique. Une équipe IT réduite de moitié met deux fois plus de temps à détecter une intrusion. Un attaquant qui entre le 24 décembre dispose d'une dizaine de jours d'avance avant qu'un œil expert examine les journaux. Et dix jours, c'est une éternité en informatique offensive : c'est le temps de se déplacer latéralement dans le réseau, d'élever ses privilèges, de préparer l'extorsion.

Le timing des annonces CISA, GitHub et ZeroTier sur les trois derniers jours de l'année raconte cette réalité. Les éditeurs ont préféré sacrifier leurs congés plutôt que laisser les failles ouvertes quelques jours de plus. Respect.

## La vraie leçon : ton inventaire, c'est ta sécurité

Derrière ces huit failles, huit produits, huit correctifs, se cache un problème structurel que la CISA répète à chaque publication : **la plupart des organisations ne savent même pas qu'elles utilisent ces logiciels**.

PaperCut installé par un prestataire en 2019 et oublié. vCenter géré par un prestataire externe jamais audité. Un agent Trellix poussé automatiquement sur des centaines de postes sans suivi de version. C'est le parc invisible, celui que personne n'inventorie, qui tombe en premier.

Une règle empirique circule chez les pentesteurs — les experts en intrusion simulée : *on ne peut pas protéger ce qu'on ne sait pas qu'on possède*. Avant de courir après chaque correctif, commence par répondre à une question simple : quels logiciels tournent sur mes serveurs, qui les a installés, et qui en est responsable aujourd'hui ?

Si la réponse est « euh », alors la faille la plus dangereuse de ton organisation n'est pas dans le catalogue de la CISA. Elle est dans ta gouvernance.

## Sources

- [CISA Flags 8 Actively Exploited Flaws in Trellix HX, VMware vCenter, and PaperCut](https://thehackernews.com/2026/12/cisa-flags-8-actively-exploited-flaws.html) — The Hacker News, 31/12/2026
- [GitHub Rushes to Fix Flaw That Could Compromise CI/CD Workflows, Temporarily Disrupting Actions](https://thehackernews.com/2026/12/github-rushes-to-fix-flaw-that-could.html) — The Hacker News, 31/12/2026
- [ZeroTier Discloses Breach Linked to Suspected Zero-Day, Urges Users to Recreate Networks](https://thehackernews.com/2026/12/zerotier-discloses-breach-linked-to.html) — The Hacker News, 31/12/2026
- [Google Rolls Out Post-Quantum TLS Protection for Supported Android 12 and Newer Devices](https://thehackernews.com/2026/12/google-rolls-out-post-quantum-tls.html) — The Hacker News, 31/12/2026
- [ThreatsDay: FBI Data Breach, Record OpenSSH Fixes, AI-Run Ransomware and 17 More Stories](https://thehackernews.com/2027/01/threatsday-fbi-data-breach-record.html) — The Hacker News, 01/01/2027