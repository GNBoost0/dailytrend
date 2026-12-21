---
title: "Acronis : tes sauvegardes sont devenues la porte d'entrée des hackers"
description: "Deux failles critiques dans les plugins Acronis sont activement exploitées sur des serveurs Linux. Voici pourquoi tes backups sont la nouvelle cible numéro un."
date: "2026-12-21"
topic: "cyber"
tags: ["acronis", "vulnerabilites", "serveurs", "cpanel", "linux"]
image: "/images/articles/acronis-tes-sauvegardes-sont-devenues-la-porte-dentree-des-hackers.jpg"
author: "DailyTrend"
readingTime: 8
---

Ironie cruelle : l'outil chargé de te protéger d'un piratage est devenu le moyen le plus simple de pirater ton serveur. C'est exactement ce qui se joue en ce moment avec Acronis, l'un des géants mondiaux de la sauvegarde.

Depuis le 18 décembre, deux vagues successives de failles critiques dans les plugins de sauvegarde Acronis sont activement exploitées par des attaquants. Cible : les serveurs d'hébergement Linux, souvent gérés via cPanel. Le point d'entrée favori des pirates ? Le fameux plugin d'agent de sauvegarde installé sur des milliers de machines.

## Le scénario : une faille qui donne les clés du royaume

Reprenons dans l'ordre, parce que l'histoire s'est accélérée en trois jours.

Le 18 décembre, The Hacker News révèle que deux failles supplémentaires dans les plugins Acronis sont exploitées pour des attaques d'élévation de privilèges sur les serveurs équipés de cPanel. Traduction : un attaquant qui a un accès limité au serveur peut se donner les droits de l'administrateur système, le fameux root. Une fois root, il contrôle tout.

Le lendemain, 19 décembre, même média : deux autres vulnérabilités, elles aussi dans des plugins de sauvegarde Acronis, menacent les serveurs d'hébergement Linux. Le tableau s'assombrit à chaque publication.

Pour comprendre pourquoi c'est grave, un détour technique rapide et sans jargon inutile :

- **cPanel** : le panneau de contrôle le plus répandu chez les hébergeurs mutualisés. Des millions de sites en dépendent.
- **Plugin Acronis** : un petit logiciel qui s'installe sur chaque serveur pour piloter les sauvegardes. Il tourne avec des privilèges élevés, parce qu'il doit lire tous les fichiers pour les copier.
- **Élévation de privilèges** : l'attaque par laquelle un compte secondaire — celui d'un client de l'hébergeur, par exemple — récupère les droits root.

Tu vois le problème ? Un outil qui, par conception, a accès à tout devient le vecteur par lequel un attaquant prend le contrôle de tout. C'est le serpent qui se mord la queue.

## Pourquoi les sauvegardes sont la cible parfaite

Ce n'est pas un hasard si les attaquants se ruent sur cette couche logicielle. Les outils de backup concentrent trois atouts dream pour un pirate :

| Atout pour l'attaquant | Explication |
|---|---|
| Accès total aux fichiers | L'agent de sauvegarde lit tout le disque pour fonctionner |
| Privilèges élevés | Il tourne souvent en root ou quasi-root |
| Peu surveillé | Personne ne pense à patcher un plugin de backup |

Le troisième point est le plus insidieux. Les équipes sysadmin mettent à jour le noyau, le serveur web, la base de données. Le plugin de sauvegarde ? Il tourne depuis deux ans, personne ne l'a touché. C'est la porte dérobée parfaite, cachée en pleine lumière.

Ce scénario rappelle furieusement celui qu'on a détaillé il y a quelques jours avec [Node.js 26, où une simple ligne de JSON suffisait à prendre la main sur un serveur](/cyber/nodejs-26-une-ligne-de-json-suffit-pour-prendre-la-main-sur-un-serveur). Même logique : un composant banal, présent partout, jamais suspecté.

## La mécanique d'attaque, étape par étape

D'après les informations relayées par The Hacker News, l'enchaînement ressemble à ceci :

1. **Reconnaissance.** L'attaquant scanne internet à la recherche de serveurs exposant une version vulnérable du plugin Acronis.
2. **Foothold initial.** Il obtient un premier accès, parfois via un compte client légitime d'un hébergeur mutualisé.
3. **Exploitation de la faille.** Le plugin Acronis vulnérable lui permet de remonter les privilèges jusqu'à root.
4. **Contrôle total.** Installation d'un accès persistant, modification des fichiers, voire sabotage des sauvegardes elles-mêmes.

L'étape 4 est celle qui fait froid dans le dos. Un attaquant root peut supprimer ou corrompre les sauvegardes. Résultat : tu te fais compromettre, tu veux restaurer, et... plus rien. La copie de secours a été effacée par celui-là même que tu fuyais.

C'est la stratégie de doubles frappes déjà observée chez les groupes de rançongiciels : d'abord détruire les backups, ensuite chiffrer la production. Sans copie de secours, la pression sur la victime est maximale. Ça n'est pas le cas ici, mais la mécanique technique ouvre exactement cette porte.

## La semaine des failles d'authentification

Le cas Acronis ne sort pas de nulle part. Il s'inscrit dans une semaine particulièrement dense en failles critiques exploitées, et surtout dans un pattern précis : des vulnérabilités d'exécution de code sans authentification préalable.

Trois exemples relayés ces derniers jours :

- **ServiceNow** : une faille critique de la plateforme IA permet l'exécution de code non authentifié, activement exploitée, selon The Hacker News du 18 décembre.
- **SonicWall** : le vendeur lui-même avertit de tentatives d'exploitation suspectées visant une vulnérabilité critique de sa passerelle SMA 1000, toujours selon The Hacker News.
- **Keycloak** : une faille critique du gestionnaire d'identité open source serait exploitée pour détourner des sessions, rapporte BleepingComputer le 20 décembre.

Point commun entre ces trois dossiers et Acronis ? Des composants d'infrastructure. Pas des applis grand public, mais des briques invisibles qui font tourner le web des entreprises : gestion d'identité, VPN, plateforme de services, sauvegarde. Les attaquants ont compris depuis longtemps qu'on ne casse plus le mur, on attaque les fondations.

Le deuxième point commun, plus inquiétant : la mention « activement exploité ». Selon les publications de The Hacker News des 18 et 19 décembre, ces failles ne sont pas théoriques. Des attaquants les utilisent en production, avant même que les cibles aient appliqué les correctifs.

## Le paradoxe du logiciel de protection

Il faut nommer le problème. Acronis n'est pas une entreprise négligente. C'est un acteur majeur de la sauvegarde, avec des millions de machines protégées et un historique sérieux en sécurité.

Mais le fait même de déployer un agent omnipotent sur des millions de serveurs crée une surface d'attaque colossale. Chaque plugin, chaque intégration cPanel, chaque hook système est un potentiel point de rupture. Plus l'outil a de pouvoir, plus sa compromission est catastrophique.

C'est le dilemme classique de la sécurité informatique, et il n'a pas de solution magique. L'agent de sauvegarde DOIT pouvoir lire tous les fichiers, sinon il ne sauvegarde rien. Mais ce pouvoir absolu, s'il est détourné, détruit la sécurité de toute la machine.

On a vu la même mécanique avec [Linux Dirty Wrap, où n'importe quel utilisateur pouvait devenir root](/cyber/linux-dirty-wrap-nimporte-quel-utilisateur-peut-devenir-root) : le composant le plus central du système devient le maillon le plus fragile dès qu'une faille s'y glisse.

## Que faire si tu gères des serveurs concernés

Passons au concret. Si tu administres des serveurs Linux avec cPanel et un agent Acronis, voici la checklist minimale.

**Vérifie ta version d'agent.** Identifie la version du plugin Acronis Backup installé sur chaque machine. Compare-la avec les bulletins de sécurité publiés par Acronis. Les détails précis des versions corrigées sont dans les avis relayés par The Hacker News.

**Applique les correctifs immédiatement.** Pas la semaine prochaine. Les failles sont exploitées activement selon les rapports des 18 et 19 décembre. Chaque jour compte.

**Vérifie l'intégrité de tes sauvegardes.** C'est le point que tout le monde oublie. Un attaquant peut avoir déjà touché tes copies. Teste une restauration complète. Vérifie les dates de modification des fichiers d'archive. Surveille les logs de l'agent pour des activités inhabituelles.

**Surveille les comptes secondaires.** Les attaques d'élévation de privilèges partent souvent d'un compte client ou d'un utilisateur légitime compromis. Révoque les accès dormants, force l'authentification à deux facteurs sur le panneau d'administration.

** cloisonne.** Si tu peux limiter les privilèges de l'agent de sauvegarde — conteneurs, comptes de service dédiés, SELinux en mode enforcing — fais-le. Moins l'agent a de pouvoir, moins sa compromission coûte cher.

## La leçon structurelle : rien n'est neutre en sécurité

Zoomons. Ce que cette affaire révèle va bien au-delà d'Acronis.

L'industrie de la cybersécurité vend des outils présentés comme des boucliers. Or chaque bouclier ajouté est aussi une surface de contact supplémentaire avec le système. Un antivirus tourne avec des privilèges maximaux. Un agent de sauvegarde lit tout. Un gestionnaire d'identités comme Keycloak contrôle toutes les sessions. Chacun de ces « protecteurs » est une cible de choix.

La conséquence pratique est simple et brutale : la sécurité d'une infrastructure est celle de son maillon le plus faible, y compris quand ce maillon est un logiciel de sécurité. La faille ServiceNow AI, l'avertissement SonicWall et les failles Keycloak de cette semaine, toutes relayées par The Hacker News et BleepingComputer, racontent exactement la même histoire.

Ça n'est pas une raison pour désinstaller tes protections. C'est une raison pour les traiter comme des actifs sensibles à part entière : patchés en priorité, surveillés étroitement, à privilèges limités.

On avait déjà vu avec [SUOMIRAT, ce backdoor Rust qui se propageait via de fausses erreurs](/cyber/suomirat-ce-backdoor-rust-se-propage-comme-un-ver-via-tes-fausses-erreurs), que les attaquants aimaient se cacher dans les interstices du quotidien. L'affaire Acronis pousse la logique plus loin : ils se cachent désormais dans l'outillage de défense lui-même.

## Le calendrier qui inquiète

Un dernier détail mérite attention. Les deux vagues de publication — 18 puis 19 décembre — sont arrivées en pleine période de fêtes. Coïncidence ? Probablement pour les dates de divulgation, qui dépendent des chercheurs et du coordinateur.

Mais l'exploitation, elle, ne prend pas de vacances. Les équipes sécurité sont en effectif réduit fin décembre. Les fenêtres de patching se referment. Les attaquants le savent parfaitement. Historiquement, plusieurs grandes campagnes d'intrusion ont démarré pendant les congés, quand la vigilance baisse.

Si tu gères de l'infrastructure, considère les deux prochaines semaines comme une période de haute tension. Vérifie tes alertes même depuis le canapé.

## Sources

- [Hackers Exploit Two More Acronis Backup Flaws in cPanel Privilege Escalation Attacks](https://thehackernews.com/2026/12/hackers-exploit-two-more-acronis-backup.html) — The Hacker News, 18/12/2026
- [Hackers Exploit Two Acronis Backup Plugin Flaws Threatening Linux Hosting Servers](https://thehackernews.com/2026/12/hackers-exploit-two-acronis-backup.html) — The Hacker News, 19/12/2026
- [Critical ServiceNow AI Platform Bug Exploited in Attacks](https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html) — The Hacker News, 18/12/2026
- [SonicWall Warns of Suspected Exploitation Attempts Targeting Critical SMA 1000 Vulnerability](https://thehackernews.com/2026/12/sonicwall-warns-of-suspected.html) — The Hacker News, 18/12/2026
- [Critical Keycloak flaw reportedly exploited to hijack accounts](https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/) — BleepingComputer, 20/12/2026