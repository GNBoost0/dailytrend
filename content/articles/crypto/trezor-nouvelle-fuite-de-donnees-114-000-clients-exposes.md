---
title: "Trezor : nouvelle fuite de données, 114 000 clients exposés"
description: "Le fabricant de portefeuilles matériels le plus connu du secteur annonce une deuxième fuite via son prestataire Skladon. Ce qu'il faut faire si tu es concerné."
date: "2026-12-15"
topic: "crypto"
tags: ["trezor", "fuite-de-donnees", "securite", "portefeuille-materiel"]
image: "/images/articles/trezor-nouvelle-fuite-de-donnees-114-000-clients-exposes.jpg"
author: "DailyTrend"
readingTime: 8
---

C'est la nouvelle que personne ne veut lire un lundi matin : Trezor, la marque la plus respectée du secteur des portefeuilles matériels (ces petites clés USB qui protègent tes crypto), a reconnu une **deuxième fuite de données** touchant 114 000 clients. L'ironie est brutale. L'entreprise qui vend littéralement la sécurité vient d'en manquer une deuxième fois. En moins de six mois.

## Ce qui s'est passé exactement

Détaillons, parce que le diable est dans les métadonnées.

La fuite ne vient pas des serveurs de Trezor eux-mêmes. Elle vient de **Skladon**, un prestataire tchèque spécialisé dans l'archivage de documents administratifs. Le problème : quand tu crées un compte sur l'e-shop de Trezor et que tu dois vérifier ton identité (procédure KYC, *Know Your Customer*, imposée par la réglementation européenne), tes documents transitent par ce prestataire.

Selon Trezor, les données exposées incluent :

- Noms et prénoms
- Adresses postales
- Numéros de téléphone
- Copies de documents d'identité pour une partie des clients
- Adresses e-mail

Ce que la fuite **ne contient pas**, et c'est le point crucial : aucune clé privée, aucune seed phrase, aucun accès aux fonds. Les portefeuilles matériels Trezor eux-mêmes n'ont pas été compromis. La blockchain n'a pas été touchée. C'est la couche administrative, celle qui entoure le produit, qui a lâché.

L'information a été confirmée par Trezor dans un communiqué relayé par Cointelegraph le 14 décembre 2026. L'entreprise parle de "données supplémentaires" découvertes dans la fuite initiale — ce qui signifie que le périmètre de la première annonce a été revu à la hausse. 114 000 clients, contre un chiffre inférieur lors de la première communication.

## Pourquoi c'est plus grave qu'une simple fuite classique

Tu vas me dire : une fuite d'e-mails et d'adresses, on en voit tous les mois. Vrai. Mais en crypto, le contexte change tout.

Construisons le scénario d'attaque qui inquiète les experts :

| Élément de la fuite | Ce qu'un attaquant peut en faire |
|---|---|
| Nom + adresse e-mail | Cibler précisément des détenteurs de crypto |
| Numéro de téléphone | Tentatives de **SIM swapping** (détournement de ta carte SIM) |
| Copie de pièce d'identité | Ingénierie sociale crédible auprès du support de ton opérateur ou de ta banque |
| Adresse postale | Envoi de faux courriers "officiels" Trezor |

La combinaison "identité vérifiée + produit crypto" est une pépite pour les criminels. La fuite dit implicitement à un attaquant : *cette personne possède probablement des crypto et a acheté un portefeuille matériel*. C'est une liste de cibles pré-qualifiées.

Et Trezor le sait très bien, puisque l'entreprise avait déjà documenté des campagnes de **phishing par courrier postal** après une fuite antérieure : de faux colis, de fausses lettres d'"urgence de sécurité" invitant les victimes à entrer leur seed phrase sur un site frauduleux. C'est LE vecteur d'attaque numéro un contre les détenteurs de portefeuilles matériels, et il fonctionne.

## SIM swapping et phishing : les deux menaces concrètes

Décomposons les deux risques principaux, en langage clair.

### Le SIM swapping

Un attaquant contacte ton opérateur mobile, se fait passer pour toi (avec l'aide des informations de la fuite), et fait transférer ton numéro vers une carte SIM qu'il contrôle. Une fois ton numéro entre ses mains, il reçoit tes codes SMS et peut contourner l'authentification à deux facteurs de tes comptes e-mail, exchange, banque.

Ta défense : appelle ton opérateur **aujourd'hui** et demande un code PIN ou un mot de passe sur ton compte téléphonique, pour bloquer tout transfert non autorisé. Cinq minutes d'appel, une protection majeure.

### Le phishing ciblé

Attends-toi à des e-mails ultra-personnalisés dans les semaines qui viennent. Ils citeront ton vrai nom, ta vraie adresse, parfois ton vrai numéro de commande. Ils imiteront Trezor à la perfection. Certains évoqueront une "faille de sécurité critique" exigeant une "migration de ton portefeuille".

La règle absolue : **personne, jamais, ne te demandera ta seed phrase**. Ni Trezor, ni le support, ni "la sécurité". Les 12 ou 24 mots de ta phrase de récupération ne quittent jamais ton portefeuille. Si un site, un e-mail ou un appel te les demande, c'est une arnaque à 100 %. Sans exception.

## Le vrai débat : pourquoi un fabricant de sécurité externalise ton identité

C'est ici que l'histoire devient plus intéressante que la simple fuite.

Trezor fabrique des portefeuilles matériels dont la philosophie même est de **minimiser la confiance** : ta clé privée ne quitte jamais la puce sécurisée, aucune donnée sensible ne transite par leurs serveurs. Le produit est conçu pour ne dépendre de personne.

Mais la boutique en ligne, elle, dépend d'un prestataire tiers de conformité réglementaire. C'est le paradoxe structurel du secteur : plus la réglementation impose de vérification d'identité — et on a vu avec la mise en œuvre de MiCA en Europe à quel point ce cadre s'est durci ([notre analyse ici](/crypto/exode-crypto-ou-sont-partis-les-traders-chasses-par-mica)) — plus les plateformes accumulent de données personnelles, et plus elles créent de points de défaillance.

Le produit est décentralisé. La conformité, elle, est un coffre-fort centralisé de documents d'identité. Et les coffres-forts centralisés, on le redécouvre à chaque fuite, finissent par fuir.

On a vu exactement le même schéma côté cyber avec la compromission de GitHub via un sous-traitant : [4 300 dépôts internes exposés, la faute à un prestataire](/cyber/github-4-300-depots-internes-compromis-la-faute-a-un-sous-traitant). La chaîne d'approvisionnement logicielle et la chaîne de conformité réglementaire partagent la même faiblesse : le maillon le plus faible n'est jamais là où on investit le plus.

## Ce que tu dois faire si tu es concerné

Plan d'action concret, par ordre de priorité :

1. **Ne panique pas sur tes fonds.** Les portefeuilles Trezor fonctionnent normalement. Tes clés privées ne sont pas dans la fuite.
2. **Vérifie** si tu as créé un compte sur l'e-shop Trezor et effectué une vérification d'identité. Trezor contacte directement les clients touchés.
3. **Change ton mot de passe** associé à l'e-mail utilisé pour la commande, et active l'A2F par application (pas par SMS).
4. **Appelle ton opérateur mobile** pour verrouiller ton compte contre le SIM swapping.
5. **Ignore tout e-mail ou courrier** qui te demande ta seed phrase, même s'il cite tes vraies coordonnées. Vérifie les annonces uniquement sur le site officiel et le blog de Trezor.
6. **Surveille tes comptes** e-mail, exchange et bancaires pour tout signe de tentative de récupération de mot de passe.

Petite précision utile : la fuite ne concerne pas l'utilisation du portefeuille en lui-même. Tu peux utiliser ton Trezor sans compte e-shop. Beaucoup d'utilisateurs n'ont jamais créé de compte en achetant via un revendeur — ceux-là ne sont pas concernés par cette fuite spécifique.

## Le secteur sous pression

Cette fuite arrive dans une semaine déjà chargée pour l'actualité sécurité-régulation du secteur.

Aux États-Unis, le département de la Justice a annoncé le démantèlement du réseau de ransomware Akira, avec une saisie de 3 millions de dollars en USDT — un retour de bâton contre les criminels qui utilisaient précisément les crypto comme canal de rançon. Et l'OCC, le régulateur bancaire américain, a lancé son programme de licences pour émetteurs sous le nouveau cadre fédéral.

Le contraste est frappant : les pouvoirs publics durcissent et structurent le secteur à grande échelle, pendant que la couche "customer data" des acteurs eux-mêmes reste fragile. On l'a écrit récemment : [l'AMF français change complètement de rôle](/crypto/amf-crypto-lautorite-francaise-change-completement-de-role) et le cadre européen [enseigne déjà des leçons](/crypto/amf-crypto-lautorite-francaise-change-completement-de-role) sur la conformité. Mais aucun texte ne protège contre un prestataire de conformité négligent.

C'est le point que je veux marteler : **la régulation crée les données, elle ne les protège pas.** MiCA et ses cousins américains obligent les plateformes à collecter, vérifier et stocker des documents d'identité en masse. Ils n'imposent presque rien sur la qualité de ce stockage. Le GDPR existe, certes, avec ses amendes a posteriori. Mais entre la collecte et la sanction, il y a la fuite. Et ta pièce d'identité, une fois en circulation sur les forums criminels, ne revient jamais.

## Le précédent : Trezor n'en est pas à sa première fuite

Pour être juste dans le récit, rappelons que Trezor avait déjà été touché en 2024 via une compromission de son système de support (Zendesk), qui avait exposé les coordonnées d'environ 66 000 clients. Cette affaire avait donné lieu à des campagnes de phishing physique par courrier postal, certaines étonnamment élaborées : enveloppes officielles, branding Trezor copié, consigne d'entrer sa seed phrase sur un site miroir.

Le schéma 2024 → 2026 pose une vraie question de récurrence. Deux fuites sur la même couche administrative, via deux canaux différents (support, puis prestataire KYC). Ce n'est plus de la malchance isolée, c'est un pattérn de surface d'attaque mal maîtrisée autour d'un produit pourtant solide.

Ce que j'attends désormais de Trezor, et ce que tu es en droit d'attendre :

- **Minimisation radicale des données** : pourquoi conserver des copies de pièces d'identité après vérification ? Une vérification effectuée n'a pas besoin d'être archivée en clair indéfiniment.
- **Un audit indépendant** de la chaîne de prestataires, publié.
- **Un engagement public** sur les délais de purge des documents KYC.

Le paradoxe, c'est que ces fuites ne remettent pas en cause la technologie. Si tu veux le fond du problème, ta protection ultime ne dépend d'aucune entreprise : une seed phrase sur papier (ou gravée en métal), jamais photographiée, jamais tapée en ligne, jamais stockée dans un cloud. Le portefeuille matériel protège tes clés. Toi, tu dois protéger ton identité — parce que visiblement, personne d'autre ne le fera.

## Sources
- [Trezor says more data leaked from Skladon, affecting 114K customers](https://cointelegraph.com/news/trezor-says-more-data-leaked-from-skladon-affecting-114k-customers?utm_source=rss_feed&utm_medium=rss&utm_campaign=rss_partner_inbound) — Cointelegraph, 14/12/2026
- [Here's what happened in crypto today](https://cointelegraph.com/news/what-happened-in-crypto-today?utm_source=rss_feed&utm_medium=rss&utm_campaign=rss_partner_inbound) — Cointelegraph, 14/12/2026
- [US disrupts Akira ransomware network following $3M USDT seizure](https://cointelegraph.com/news/us-3m-usdt-seizure-crackdown-400m-ransomware-network?utm_source=rss_feed&utm_medium=rss&utm_campaign=rss_partner_inbound) — Cointelegraph, 14/12/2026
- [US regulator kicks off stablecoin licensing under new federal rules](https://cointelegraph.com/news/us-regulator-occ-genius-act-stablecoin-licensing-new-rules?utm_source=rss_feed&utm_medium=rss&utm_campaign=rss_partner_inbound) — Cointelegraph, 14/12/2026
- [GitHub : 4 300 dépôts internes compromis, la faute à un sous-traitant](/cyber/github-4-300-depots-internes-compromis-la-faute-a-un-sous-traitant) — DailyTrend, 14/12/2026