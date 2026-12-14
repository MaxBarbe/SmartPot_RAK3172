# V5 assemblée — export mécanique

Export du 2 décembre 2026 à partir de la V5 avec antenne GEO010 868 MHz et VBAT_OK → R10/R11 → PA7. R10 et R11 sont au dos.

- `SmartPot_V5_assemblee.step` : carte avec les modèles de composants associés, composants DNP exclus, et cuivre des pads (dont antenne).
- `V5_dessus.png`, `V5_dessous.png` : vues KiCad, composants DNP exclus.

Carte : 30 × 60 mm, épaisseur nominale 0,8 mm. Origine d’export : (50,50) mm dans le PCB KiCad, soit le coin de la carte. Vérifier l’orientation et le dégagement sous les deux résistances avant intégration au pot.

Cet export sert à l’intégration mécanique ; il ne constitue pas un modèle électromagnétique CST complet. Le supercondensateur externe n’est pas modélisé et la V5 reste provisoire.

SHA256 du PCB source : ef6bda1ed75df6b18e85b305d576b81ba8abf6379c9a06260e387fe8beada281
