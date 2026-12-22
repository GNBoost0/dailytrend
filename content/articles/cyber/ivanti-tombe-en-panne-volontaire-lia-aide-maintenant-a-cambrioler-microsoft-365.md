---
title: "Ivanti tombe en panne volontaire : l'IA aide maintenant à cambrioler Microsoft 365"
description: "Ivanti a coupé son cloud après un vol d'identifiants, Microsoft blâme un groupe assisté par IA. Décryptage d'une attaque qui change la donne."
date: "2026-12-22"
topic: "cyber"
tags: ["ivanti", "microsoft-365", "identifiants", "cloud", "ia"]
image: "/images/articles/ivanti-tombe-en-panne-volontaire-lia-aide-maintenant-a-cambrioler-microsoft-365.jpg"
author: "DailyTrend"
readingTime: 7
---

Ivanti a débranché son propre service informatique. Volontairement. Le fournisseur de logiciels d'entreprise a pris sa plateforme Cloud Service Management hors ligne après avoir découvert que des assaillants utilisaient des identifiants volés pour pénétrer des environnements Microsoft 365 de ses clients, selon The Hacker News du 22 décembre 2026.

Et ce n'est pas un incident isolé. À quelques heures d'intervalle, Microsoft a attribué une partie de ces activités à un groupe surnommé Storm-3429, dont les campagnes semblent être « assistées par IA ». Le même jour, l'éditeur marketing ClickDimensions débranchait aussi sa plateforme, après le même type d'abus sur dix-huit environnements clients. Trois sociétés, le même schéma, la même semaine de Noël.

## Que s'est-il passé exactement ?

Reprenons dans l'ordre, parce que l'enchaînement dit beaucoup sur les méthodes actuelles.

Le 22 décembre vers minuit, The Hacker News révèle qu'Ivanti a isolé son service Cloud ITSM (l'outil de gestion de tickets et de support informatique hébergé). Selon le communiqué de l'entreprise relayé par le média, des assaillants avaient obtenu des identifiants d'un client — probablement via un vol de session ou une infobase — puis s'en étaient servis pour pivoter vers des locataires Microsoft 365.

Une heure plus tard, un second article tombe : Microsoft publie son analyse et nomme le responsable présumé. Storm-3429. Un groupe inconnu du grand public, mais connu des équipes de traque de l'éditeur, qui opère depuis plusieurs mois en abusant des identifiants compromis plutôt qu'en exploitant des failles logicielles.

Puis, à 7 h 56, c'est au tour de ClickDimensions. Cette plateforme de marketing automation, très utilisée par les entreprises B2B, a détecté un abus de ses « app secrets » — des clés techniques qui permettent à l'application d'interagir avec les environnements de ses clients — sur dix-huit locataires. L'éditeur a réagi de la même façon : coupure totale, enquête, rotation de toutes les clés.

Trois incidents, un point commun : **personne n'a « cassé » un logiciel**. Les assaillants sont entrés avec des clés légitimes.

## Le nouveau visage de l'intrusion : la porte est déjà ouverte

Pendant des années, le scénario classique de l'attaque informatique ressemblait à un cambriolage : on cherche la fenêtre mal fermée (une faille), on force la serrure (un exploit), on entre. Les campagnes récentes de Storm-3429 racontent autre chose.

Là, on sonne à la porte avec les vraies clés du propriétaire. Les identifiants ont été volés ailleurs — par hameçonnage, par une infobase, par un token de session intercepté — puis réutilisés dans des environnements où ils sont encore considérés comme valides. Le système ne détecte rien d'anormal, parce que techniquement, rien n'est anormal.

Microsoft pousse l'analyse un cran plus loin. Selon le rapport de l'éditeur relayé par The Hacker News le 22 décembre, le groupe Storm-3429 est suspecté d'utiliser des outils d'intelligence artificielle pour conduire ses campagnes. En clair : automatisation des tentatives de connexion, adaptation des messages d'hameçonnage au contexte de chaque cible, et peut-être génération de pièces jointes personnalisées.

Je sais ce que tu penses : « encore l'IA dans tout et n'importe quoi ». Sauf que Microsoft ne fait pas cette affirmation à la légère. L'éditeur dispose de télémétrie interne — les signaux envoyés par des millions de machines Windows et de locataires M365 — qui lui permet de comparer des patterns d'attaque. Et les campagnes de Storm-3429 montrent une vitesse et une variété de ciblage que l'humain seul peine à atteindre.

Ce n'est pas la première fois que la sécurité informatique se retrouve dépassée par des évolutions technologiques. On a vu récemment comment [un simple faux entretien d'embauche suffisait à faire tomber un gestionnaire de mots de passe](/cyber/1password-un-faux-entretien-dembauche-suffit-a-faire-tomber-le-coffre-fort) pourtant réputé inviolable. Même logique : on ne casse pas la serrure, on convainc quelqu'un de l'ouvrir. L'IA rend simplement cette persuasion industrielle.

## Pourquoi « tout couper » est devenu la réponse par défaut

Le geste d'Ivanti mérite qu'on s'y arrête. Couper un service cloud utilisé par des milliers d'entreprises en pleine semaine de fêtes, c'est brutal. Chaque minute hors ligne coûte de l'argent, des SLA violés, des clients mécontents.

Mais c'est aussi probablement la seule bonne décision. Voici pourquoi.

| Scénario | Conséquence si on laisse tourner | Conséquence si on coupe |
|---|---|---|
| Clés applicatives compromises | Assaillants continuent de pivoter vers les locataires M365 | Propagation stoppée net |
| Sessions actives volées | Accès maintenu tant que les tokens ne sont pas révoqués | Tokens invalidés lors de la coupure |
| Enquête en cours | Preuves écrasées par le trafic normal | Image forensique propre |

C'est exactement le raisonnement qu'avait suivi [Acronis quand ses sauvegardes sont devenues la cible](/cyber/acronis-tes-sauvegardes-sont-devenues-la-porte-dentree-des-hackers) : la priorité n'est plus la disponibilité, c'est la contention. Un virage culturel complet pour des éditeurs SaaS dont la promesse commerciale repose justement sur la disponibilité permanente.

ClickDimensions a suivi la même doctrine. Selon The Hacker News, l'éditeur a confirmé l'abus de secrets applicatifs sur dix-huit locataires, a coupé la plateforme, puis entrepris de régénérer l'ensemble de ses clés. Long, coûteux, mais indispensable : une clé laissée active est une porte laissée ouverte.

## La faille RCS de Google Messages : un autre symptôme du même mal

Le même week-end, un chercheur en sécurité a publié une démonstration troublante : en enchaînant une faille dans le traitement des pièces jointes RCS (Rich Communication Services, le protocole de messagerie enrichie qui remplace peu à peu le SMS) avec un autre problème dans Google Messages, il parvient à exécuter du code arbitraire **sans aucune interaction de la victime**. Zéro clic. Le téléphone exécute, tu ne touches à rien.

Selon The Hacker News du 21 décembre, cette chaîne d'exploitation — la faille RCS a été corrigée, mais la démonstration reste éloquente — illustre la convergence de deux tendances : les surfaces d'attaque se multiplient sur les terminaux, pendant que les attaquants industrialisent la première étape de l'intrusion.

Et pendant ce temps, en France, le e-commerce encaisse. Selon Les Échos du 21 décembre, les sites d'E.Leclerc, FNAC Darty ou Ikea font face à une « très forte accélération » des attaques informatiques à la veille des fêtes. Les périodes de pic commercial — Black Friday, Noël — sont structurellement les plus propices : équipes support saturées, alertes noyées dans le bruit, transactions anormales plus difficiles à repérer. Le télépéage Fulli a lui aussi confirmé une attaque visant les informations de ses clients, selon le suivi French Breaches du 21 décembre.

## Ce que l'affaire Storm-3429 change pour toi

Restons concrets. Que tu gères l'informatique d'une PME ou que tu sois simplement salarié avec un compte Microsoft 365, voici les enseignements actionnables de cette semaine.

### 1. La sécurité des identités prime sur tout le reste

Le point commun des trois incidents : des identifiants valides, pas des failles logicielles. Ton budget prioritaire n'est pas un antivirus supplémentaire, c'est l'authentification multifacteur résistante au « MFA fatigue » (les assaillants bombardent de notifications jusqu'à ce que la victime accepte), et les clés d'accès type passkeys quand elles sont disponibles.

### 2. Vérifie qui a accès à tes secrets applicatifs

L'incident ClickDimensions repose sur des « app secrets ». Ces clés vivent souvent dans des fichiers de configuration, des dépôts de code, des tableaux partagés. Fais l'inventaire. Rotations régulières, stockage dédié (un coffre de secrets, pas un tableur), journalisation des usages. Une clé qui ne devrait servir que sur un serveur précis ne devrait jamais apparaître ailleurs.

### 3. Surveille les connexions « anormales mais légitimes »

Paradoxe de ces attaques : tout semble normal dans les journaux, puisque les identifiants sont corrects. Ce qui trahit l'assaillant, ce sont les anomalies de comportement : connexion depuis un pays inhabituel, horaires atypiques, volume de requêtes OAuth inhabituel. Microsoft expose ces signaux dans ses journaux d'audit M365 — à condition de les activer et de les lire.

### 4. Prépare un plan de coupure

La décision d'Ivanti n'a été possible que parce qu'un scénario existait. Si un fournisseur critique de ta boîte se faisait compromettre demain, saurais-tu quels services dépendent de lui ? Quelles clés révoquer en priorité ? Ce plan « de secours » se rédige avant l'incident, pas pendant.

## Le angle sombre de l'affaire ShinyHunters

Un dernier fait, rapporté par The Hacker News le 22 décembre, mérite d'être cité tant il est inhabituel : un suspect du groupe ShinyHunters — tristement célèbre pour des intrusions massives chez de grandes entreprises — est accusé d'avoir projeté d'assassiner un ancien chercheur de Google et un ex-membre de son propre groupe. Selon des documents judiciaires rapportés par le média, les motivations tiennent à la fois à la vengeance et à la prévention d'une coopération avec la justice.

Ce détail peut sembler anecdotique. Il ne l'est pas. Il rappelle que derrière ces campagnes d'« abus d'identifiants » parfois décrites en termes cliniques, il y a des organisations criminelles structurées, avec des enjeux de pouvoir internes, des règllements de comptes et une pression croissante des enquêtes internationales. Plus les autorités serrent l'étau, plus le monde souterrain devient instable — et imprévisible.

## Ce qu'il faut retenir de cette semaine

Trois éditeurs touchés en une semaine, une attaque assistée par IA selon Microsoft, une faille zéro-clic démontrée sur Android, une accélération des attaques contre le e-commerce français à J-3 de Noël. Le tableau est dense. Mais la leçon est simple et elle ne change pas d'une semaine à l'autre.

L'architecture de la confiance numérique — des identifiants, des clés, des jetons de session — est devenue le champ de bataille principal. Les logiciels se patchent, [les failles se corrigent](/cyber/nodejs-26-une-ligne-de-json-suffit-pour-prendre-la-main-sur-un-serveur). Mais une clé volée reste une clé fonctionnelle jusqu'à ce que quelqu'un prenne la peine de changer la serrure.

Ivanti, ClickDimensions et Microsoft viennent de nous montrer, chacun à leur façon, que le réflexe de couper net et de tout régénérer est en train de devenir la norme. Apprends-la avant d'en avoir besoin.

## Sources
- [Ivanti Takes Cloud ITSM Offline After Attackers Use Stolen Credentials to Access Microsoft 365](https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html) — The Hacker News, 22/12/2026
- [Microsoft Links Ivanti Credential Abuse to Suspected AI-Assisted Storm-3429 Campaign](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html) — The Hacker News, 22/12/2026
- [ClickDimensions Takes Platform Offline as Hackers Abuse App Secrets Across 18 Tenants](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html) — The Hacker News, 22/12/2026
- [Researcher Chains RCS Attachment Flaw to Zero-Click Code Execution in Google Messages](https://thehackernews.com/2026/12/researcher-chains-rcs-attachment-flaw.html) — The Hacker News, 21/12/2026
- [ShinyHunters Suspect Accused of Plotting to Kill Former Google Researcher and Ex-Group Member](https://thehackernews.com/2026/12/shinyhunters-suspect-accused-of.html) — The Hacker News, 22/12/2026
- [E.Leclerc, FNAC Darty, Ikea… L'e-commerce connaît une « très forte accélération » des cyberattaques à la veille des fêtes](https://news.google.com/rss/articles/CBMijwJBVV95cUxOQXZ2VlhpSU91dS1QcVRwNGJLNTN2NDFfWXdvVExneW5NdGNGQ1d3Wnd1T2pSQ0lSWE9aOFYxYWY3TjZRZUItUldUaUpsUThrb1ZFeXBXWXFSQTl0VU96UmN5ZVNjWERHMkFORTQ3YW83MEdMcGl5RkVuZ19qRE05aWlucmR3WUR1Q2szWTVqYXpVemRxemI5cWdRRTZIWnVkbFJabzFfb1BYS2pVT1RpMUUyQ3RUTGJuSFpXMjNURFNHN2JNMjVGRFlyQ01aWnd3OU9odXEyYWRaMWZ3M2NLQnpsRndfVFdtX0N2UDJKTnFJYWVKNHZlRkt6OGdfRTA0MDFDLU8xeGZhZW5KVzQw?oc=5) — Les Échos, 21/12/2026
- [Fulli : cyberattaque visant les données des clients du télépéage](https://news.google.com/rss/articles/CBMiugFBVV95cUxNT3lOOXdZdGVrOG5jZ1N3RUg0eFc3LXpxTFhfQ3hLU0hKMmw2ZzdlMFBuSmdqOTVIWEF5VlBKel9keFRuVEJqREVXdUJoZzN1dV9xRUdMQm9oUkhrTmZCNmNwYnJvQ1pxbC1NWUxQS2N2cGFhZmZZdlJfYks0MmkwY3llNnVvdW50LXFISWVHMFlGeHBXbjdWZFBJLXJVWnpoRVF2bk1NRzJnTVFfUVI0UEp5YWtoSEtXN1E?oc=5) — French Breaches, 21/12/2026