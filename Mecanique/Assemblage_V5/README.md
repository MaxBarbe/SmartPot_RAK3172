# Proposition de placement mécanique V5 — 6 décembre 2026

![V5 sous le pot, vue oblique](Pot_V5_oblique.png)

![Vue du dessous](Pot_V5_dessous.png)

La copie native **Pot_fleur_V5_GEO010** reprend le projet Shapr3D **Pot_fleur** de Maxime. Le pot original est préservé. Le STEP actuel de la V5 GEO010 est importé, orienté et centré sous le pot ; les imports des cartes précédentes sont masqués. La géométrie du pot n'a pas été redessinée. Aucun modèle tiers n'a été nécessaire.

## Fichiers

- `SmartPot_V5_position_sous_pot.step` : **carte seule positionnée**, avec composants et antenne GEO010, sans le pot. Le STEP KiCad source est inchangé ; un niveau d'assemblage STEP ajoute la transformation rigide.
- `placement.json` : transformation, référence de position et SHA-256 du STEP source.
- Les deux PNG sont des captures natives de la copie Shapr3D après import, pas des rendus de l'ancien assemblage.
- Le modèle complet pot + carte est conservé dans Shapr3D. L'export natif `.shapr` est actuellement proposé derrière une offre payante ; aucun essai ni abonnement n'a été activé.

## Position proposée et limites

Carte de 30 × 60 mm, composants vers l'extérieur. Repère repris de l'étude mécanique historique : plan arrière à X = 9,565766 mm, face de montage de référence à X = 14,770767 mm, soit 5,205001 mm de séparation nominale. La carte occupe Y = −15 à +15 mm et Z = 32,881866 à 92,881866 mm. L'import dans Shapr3D confirme visuellement le centrage, mais ne constitue pas un contrôle d'interférence complet avec le solide natif.

**Ce placement n'est pas un ensemble prêt à imprimer ou à fabriquer.** Aucun plot de fixation, vis, socle supplémentaire ou joint n'a été ajouté. Vérifier les broches traversantes, R10/R11 au dos, la hauteur des connecteurs, l'accès aux câbles et la protection contre l'eau. La zone d'antenne est proche du fond du pot : mesurer l'effet du matériau et de l'humidité sur l'accord RF. Le résultat CST isolé ne valide pas ce montage.
