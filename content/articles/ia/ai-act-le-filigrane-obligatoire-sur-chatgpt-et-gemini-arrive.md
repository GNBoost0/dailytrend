---
title: "AI Act : le filigrane obligatoire sur ChatGPT et Gemini arrive"
description: "Dès ce mercredi en Europe, les contenus générés par ChatGPT, Gemini ou Claude devront être marqués. Voici ce que ça change concrètement pour toi."
date: "2026-12-06"
topic: "ia"
tags: ["ai act", "filigrane", "chatgpt", "gemini", "europe", "régulation"]
image: "/images/articles/ai-act-le-filigrane-obligatoire-sur-chatgpt-et-gemini-arrive.jpg"
author: "DailyTrend"
readingTime: 8
---

Tape « rédige-moi un article » dans ChatGPT, publie le résultat, et c'est en théorie fini : depuis mercredi 2 décembre, l'Europe impose le marquage obligatoire des contenus générés par l'IA. Une phrase générée par une machine devra pouvoir être identifiée comme telle. Fini l'anonymat du texte synthétique.

Ça ressemble à un détail technique. C'est en réalité l'une des mesures les plus concrètes — et les plus discutées — de l'AI Act, la loi européenne sur l'intelligence artificielle adoptée en 2024. Et elle arrive pile au moment où [41,6 % des posts LinkedIn ne sont déjà plus écrits par des humains](/ia/ia-sur-linkedin-416-des-posts-ne-sont-plus-ecrits-par-des-humains). Le timing n'est pas anodin.

## Ce qui change exactement ce mercredi

Résumé brutal : les fournisseurs d'IA générative — OpenAI (ChatGPT), Google (Gemini), Anthropic (Claude), Microsoft (Copilot) et tous les autres — doivent intégrer dans leurs contenus un **marquage lisible par machine**, un « filigrane » numérique invisible à l'œil nu, rapporte ZDNET le 1er décembre.

Le principe, posé par l'article 50 de l'AI Act :

- **Toute image, audio ou vidéo générée par IA** doit contenir une métadonnée indiquant son origine artificielle.
- **Les textes générés par IA** doivent être marqués, sauf cas d'exception (textes que tu retouches fortement, usage strictement privé, recherche).
- **Les chatbots doivent dire qu'ils sont des machines** : plus question de te faire croire que tu parles à un humain.
- **Les deepfakes** doivent être clairement identifiés comme manipulés ou synthétiques.

Concrètement, quand tu génères une image avec Gemini ou DALL-E, un marqueur C2PA — un standard de traçabilité des contenus, déjà adopté par Adobe, Leica et Nikon — est censé être embarqué dans le fichier. Pour les textes, c'est plus flou, et on y reviendra.

| Obligation | Qui est concerné | Depuis quand |
|---|---|---|
| Marquage lisible par machine | Fournisseurs d'IA générative | 2 décembre 2026 |
| Divulgation des deepfakes | Créateurs et plateformes | 2 août 2026 |
| Identification des chatbots | Tous les chatbots | 2 août 2026 |
| Interdiction du scoring social | Tous les opérateurs UE | 2 février 2025 |

Si tu as suivi l'actualité de la régulation cet été, [l'AI Act a déjà changé pas mal de choses le 2 août 2026](/ia/ai-act-ce-qui-a-vraiment-change-le-2-aout-2026-pour-toi). Cette échéance de décembre marque la fin des obligations dites de « transparence », la dernière grande vague avant les sanctions pour modèles à haut risque en 2027.

## Le filigrane, comment ça marche vraiment

Ici, il faut mettre les pieds dans le plat : « filigrane » est un mot trompeur. Il ne s'agit pas d'un logo semi-transparent apposé sur l'image.

Pour **les images et vidéos**, les techniques sont solides :

- **Métadonnées cryptographiques** (standard C2PA) : une signature invisible inscrite dans le fichier, qui résiste partiellement aux captures d'écran.
- **Watermarking invisible** : des perturbations mathématiques imperceptibles dans les pixels, détectables par un outil dédié.
- **Le watermark de SynthID de Google**, par exemple, est déjà déployé sur des centaines de millions d'images générées par Imagen.

Pour **le texte**, c'est une tout autre histoire. Les métadonnées disparaissent dès que tu copies-colles dans un e-mail ou un post. Les filigranes statistiques existent — OpenAI en a déployé un pour son propre détecteur — mais ils sont fragiles : une paraphrase les casse.

Résultat : l'obligation légale de marquer le texte généré repose largement sur... la bonne foi de l'éditeur. La Commission européenne le sait et mise sur une approche pragmatique : obliger les fournisseurs à fournir les outils de marquage, et laisser les plateformes de diffusion faire le contrôle.

### Le point faible que personne n'a résolu

Fais le test toi-même : génère un texte avec ChatGPT, copie-le dans un document, et publie-le sur un forum. Aucun filigrane ne survit. La boucle est cassée dès la première copie.

C'est le gouffre entre la promesse réglementaire et la réalité technique. Un gouffre que la Commission assume en partie, parce qu'elle préfère une loi imparfaite mais appliquée, à une loi parfaite mais inapplicable. Un argument défendable, mais qui fait le jeu des faussaires.

## Pourquoi l'Europe s'y prend maintenant

Le contexte est explosif. Trois chiffres pour comprendre l'urgence :

1. **54 % des utilisateurs de ChatGPT, Gemini ou Claude ont déjà changé de marque après une recommandation d'IA**, selon une étude Havas relayée par LSA Conso le 22 novembre. L'IA n'est plus un gadget : elle fabrique des décisions d'achat à grande échelle.
2. **Les synthèses générées par IA occupent une part croissante des résultats Google**, au détriment des sites éditoriaux — la fameuse « mort du clic ».
3. **Les deepfakes se multiplient** lors des campagnes d'opinion, ce qui a accéléré le calendrier des obligations de divulgation.

Le filigrane obligatoire vise un objectif précis : **rétablir la traçabilité de l'information**. Si 54 % des consommateurs suivent les recommandations d'une IA, la question « qui parle, une machine ou un humain ? » devient une question de marché, pas seulement d'éthique.

## Ce que ça change pour toi, concrètement

### Si tu utilises l'IA au quotidien

Rien de visible, en apparence. ChatGPT continuera de fonctionner comme avant. Ce qui change :

- Le fournisseur doit fournir un **moyen de marquer** ce que son modèle produit. Dans la pratique, OpenAI, Google et Anthropic intègrent déjà des métadonnées dans leurs exportations d'images.
- Si tu publies du contenu généré **dans un cadre professionnel**, la divulgation devient une obligation légale. Un article sponsorisé écrit par IA non marqué, c'est désormais un risque juridique, pas juste une mauvaise pratique.
- Les plateformes de diffusion (X, Meta, TikTok) sont incitées à détecter et étiqueter les contenus marqués. Meta l'a fait pour les images depuis 2024, en s'appuyant sur C2PA.

### Si tu es développeur

C'est plus serré. La documentation technique est obligatoire, les modèles doivent être décrits précisément, et la fourniture d'une API sans capacité de marquage expose l'éditeur à des amendes. L'article 99 de l'AI Act prévoit jusqu'à **15 millions d'euros ou 3 % du chiffre d'affaires mondial** pour les manquements aux obligations de transparence. Ce n'est pas de la décororation.

### Si tu es journaliste ou créateur de contenu

Le marquage devient un argument de vente. « Contenu vérifié humain » est en train d'émerger comme un label de qualité. L'inverse existe aussi : l'IA non déclarée, un jour révélée, détruit la confiance. Le [cas LinkedIn](/ia/ia-sur-linkedin-416-des-posts-ne-sont-plus-ecrits-par-des-humains) montre que le contentieux éditorial de fond s'est installé : les profils les plus automatisés perdent en engagement et en crédibilité.

## Les géants préparaient le terrain depuis des mois

L'échéance de décembre n'a surpris personne dans l'industrie. La preuve par trois mouvements récents :

- **Google a formalisé Gemini 4 Argon**, sa nouvelle génération d'IA, avec des capacités de marquage C2PA intégrées d'office — positionnée frontalement contre Claude Opus 5.5 et ChatGPT 6.1, selon L'Éclaireur Fnac. La conformité réglementaire est devenue un argument commercial.
- **OpenAI a déployé un détecteur de texte généré** pour son propre modèle, avec un taux d'erreur affiché d'environ 1 % — mais seulement pour les textes produits par ChatGPT, pas par les autres.
- **Orange a lancé une application rassemblant les principales IA** (ChatGPT, Claude, Gemini) dans un seul environnement, avec des mentions de conformité affichées, rapporte « J'ai un pote dans la com » le 12 novembre. Un acteur télécoms qui devient agrégateur d'IA, c'est un signal : le marché européen se réorganise autour de la conformité.

Ajoute à ça le contexte boursier — [la grogne anti-IA s'intensifie](/finance/bourse-la-grogne-anti-ia-sintensifie-faut-il-vendre-ses-actions-tech) et Nvidia a fait chuter Wall Street cette semaine — et tu comprends que la pression n'est pas seulement technique. Elle est économique.

## Ce que le filigrane ne résoudra pas (et c'est énorme)

Sois lucide : cette réglementation a des angles morts majeurs.

**Le premier : la libre circulation du contenu.** Une image générée par un modèle non européen, publiée sur une plateforme non européenne, reste hors de portée. Le filigrane protège le marché européen, pas l'internet mondial.

**Le deuxième : les modèles open source.** Un Llama ou un Mistral auto-hébergé par un particulier échappe largement au contrôle. Rien n'empêche de générer du contenu non marqué loclement. La conformité est déléguée aux éditeurs de services, pas à la technologie elle-même.

**Le troisième : le retrait du filigrane.** Les métadonnées se suppriment d'un simple réenregistrement. Les watermarks statistiques résistent mieux mais ne sont pas incassables. La Commission mise sur un empilement de couches, pas sur une forteresse.

Face à ces limites, l'argument de Bruxelles est simple : la perfection n'existe pas, mais le statu quo — des milliards de contenus synthétiques totalement indiscernables — était pire. On peut débattre du point, mais l'échelle du problème est indéniable.

## Ce qu'il faut retenir

Trois points si tu ne devais retenir que ça :

1. **Le 2 décembre 2026, le marquage machine des contenus IA devient obligatoire en Europe** pour tous les fournisseurs de modèles génératifs, texte et images compris.
2. **La technique est solide pour les images, fragile pour les textes** — la copie-collée reste le point de rupture.
3. **Les sanctions peuvent atteindre 15 millions d'euros ou 3 % du CA mondial**, ce qui transforme une recommandation en obligation réelle.

L'enjeu de fond dépasse la technique : dans une information de plus en plus synthétique, la question n'est plus « est-ce que l'IA va remplacer les créateurs ? » mais « peut-on encore savoir qui a créé ce qu'on lit ? ». Le filigrane est une réponse partielle, imparfaite, mais c'est la première fois qu'une réglementation force la question à l'échelle d'un continent.

Prochaine étape : les obligations pour les modèles à haut risque, en 2027. Là, on ne parlera plus de filigranes, mais de système de santé, de recrutement et de crédit bancaire. Ça va être autrement plus sérieux.

## Sources

- [AI Act : dès mercredi, ChatGPT, Claude ou encore Gemini passent au filigrane obligatoire en Europe — ZDNET](https://news.google.com/rss/articles/CBMi0wFBVV95cUxObnc5NldrYktGbGdyNVk5aHVsNElaaU01WjA4SVV6V2NTU2VNTVl1NkxlVWFyS2VoX0JPa2Y2YjdxRHhBakU0QXJUTmZtdnRGR3lTc3d4QVZSUUpnVl9ORzNidVNsY0FBZVBmd1RwY3BuUlJ2UTZjTDl5ZHhZYUtobmlFMEtWa1M5NVktekZMbnFqSmdwcG15YkJ2V2Q4cEIybzZ2RDFZdTM0elZ2QUFFczhUT2RqSlRaM2M0U2tVWUhxd01BNzVXY0dRcXgwbFFmNnJz?oc=5) — 1er décembre 2026
- [Vous utilisez ChatGPT, Gemini ou Copilot : les règles changent dès ce mercredi en Europe — Les Numériques](https://news.google.com/rss/articles/CBMihAJBVV95cUxNOUNUaEtZb0Y1N0U1MjhsZUxRT0RWbnllbTFkcmZaTzFZczVFSGdtTy16ejJzbkdFaXlrajU1cXBXQUg4OWVmRVZtVzJFcExuRWpiMlVoaEhBVVhLVElLei1IR0pmQ0pSaUtQb2xzek5Db3hoM1JzbktJa3hvTHRQcl9ZRVUzZ2FWTDN4YThKV0lZeHJMMUhzUWdwZC1uTFBWcEVmZnVSc3RNaGFxYUdnN0VJc012Y2ZleGVrdzl5RE5wNC1FX2FUalN4Vkg1bUVGckRkdHJkWFg2V2ZvZFQ4VzV4OUZTVW9reUl2OFY3a1RRNEM0LXR0alh0dEl4MHg0bGJRSg?oc=5) — 30 novembre 2026
- [54 % des utilisateurs ont déjà changé de marque après une recommandation IA, selon une étude Havas — LSA Conso](https://news.google.com/rss/articles/CBMioAJBVV95cUxQM3ZfRDJhdXhhZDNjQVJoMk1qUm92NTFZNTlwaUhLblp3MS1aMDN4TkV3YUJVZ1kycUE3eXJiWmdIcFROa1k4SVdTT1haOUlkQjBDRzZsdkFSTnNQMTk5M3VLUk9hdGJBczd6b1dLaThZdFVpTUFNMURCX3JFUEx4dTV1M3l0djd6d3BBQ1ZkLWpadmN5TFViZndnWVozaGJYVnZHdEJDVEh2Z08teUpMN19NcnVONjNkSFhiTWZGbXMzYmk3RlRxenV6Q3VWSVlOeE9BNHRwSkN0dktCV1VEX2Ywb2RCNm5XUVhBSzhFQ0JuOFVQQU5IbUgyOGpCdTVqbDUtRXczQkgzdnVISzc1c2lDcDhCQnczcGVBWGg4MjI?oc=5) — 22 novembre 2026
- [Gemini 4 Argon : la nouvelle IA de Google prête à affronter Claude Opus 5.5 et ChatGPT 6.1 — L'Éclaireur Fnac](https://news.google.com/rss/articles/CBMisgFBVV95cUxORHZ1Z3ZQZlJuNTNKaGd6clNzUXEwbGxQZE5mRzREaVBlUTU0M2RFNkJZZS1WLURXaGFjdUVPR19GS3ZCcEpKWXNoREVURl9fRUdpQjlkMldmdk0wRXFMTXYwN2lmZkptTW9jdWNUSmNZUThHTUtnZ2hvYjRtQy11QUxoT1FaUGJZZmtYR3VOanhrNzhDcFFtTS02THdERWFzTlo0SDVLYU9ydC15OGV4aVhn?oc=5) — 1er octobre 2026
- [ChatGPT, Claude, Gemini… Orange rassemble les principales IA dans une appli ouverte à tous — J'ai un pote dans la com](https://news.google.com/rss/articles/CBMiggFBVV95cUxPcWVRc3NWek56RmxDWFBqZGFHNXRacDV3RmxyZjFmS2VoaVoyN0did3NsR2RrSFBnVnJwVnRlZklCQkhrbjh1QURiVHdUalR3LVRCS3RidGl2QkxyN0VQQUVpSmF5ZTFkTXlOdjU1RFh6VGdGUDJDdEYya0hsUUp6ZVNn?oc=5) — 12 novembre 2026