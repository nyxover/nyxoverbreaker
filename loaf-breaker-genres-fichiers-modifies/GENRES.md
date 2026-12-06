# LOAF BREAKER, version genres

Cette version reprend LOAF BREAKER et ajoute quatre kicks pour l'électro, l'electro house, le French touch et le chiptune. Le reste (breaks, séquenceur, moteur, snares et hats) ne change pas.

## Quel kick pour quel genre

Les kicks se choisissent dans la page PRESET du menu KICK (K1).

| Genre | Kick (K1) | Caractère |
| --- | --- | --- |
| Électro | **ELECTRO** (nouveau) | Sub à 50 Hz, descente à -40 dB vers 480 ms, attaque courte vers 110 Hz, sans drive |
| Electro house | **E-HOUSE** (nouveau) | Sub à 45 Hz, descente à -40 dB vers 390 ms, attaque plus dure, un peu de distorsion, KICK EQ basses +3 dB |
| French touch | **FRENCH** (nouveau) | Sub à 49 Hz, descente à -40 dB vers 690 ms, plus rond et chaud |
| Hard techno | TERROR, SPINE, TECHNO | Déjà là, inchangés |
| Gabber | GABBER | Déjà là, drive à 95 % |
| Chiptune | **CHIPTUNE** (nouveau) | Blip de 25 ms vers 160 Hz, clic à 9 kHz, couche GRIT en modulation en anneau |

## Ce qui a changé

Quatre presets ont été remplacés. Les nouveaux occupent les mêmes emplacements dans le menu, donc les autres presets et leurs réglages ne bougent pas :

- INDUSTRIAL devient ELECTRO
- EARLY HC devient E-HOUSE
- MILLENNIUM devient FRENCH
- DOOMCORE devient CHIPTUNE

Fichiers touchés :

- `app/dsp/kick.c` : noms, valeurs des couches et effets des quatre presets
- `app/app.c` : réglages annexes de ces quatre presets (SYNTH, LAB, KICK EQ)
- `app/dsp/kick.h` : commentaires
- `app/site/editor_opts.js`, `app/site/vst.html`, `app/site/controlmap.html` : noms affichés dans le Studio et sur les pages du site

Si tu as des kicks mémorisés qui partaient de ces quatre presets, vérifie leur son : le point de départ a changé.

## Mesures

J'ai réglé les kicks à partir du tableau de paramètres du moteur (chaque bouton correspond à une fréquence ou une durée précise). Puis j'ai rendu chaque preset et mesuré le résultat. Le 909 d'origine sert de contrôle : il tombe à 52 Hz et descend à -40 dB vers 620 ms, ce qui colle à sa description dans le code (614 ms).

| Preset | Fréquence de la queue | Descente à -40 dB |
| --- | --- | --- |
| ELECTRO | 50 Hz | 479 ms |
| E-HOUSE | 45 Hz | 386 ms |
| FRENCH | 49 Hz | 686 ms |
| CHIPTUNE | blip vers 160 Hz | 99 ms |

## Ce qui n'est pas vérifié

- **Je n'ai pas écouté ces kicks.** Les fréquences et les durées sont mesurées, mais le punch et le caractère se jugent à l'oreille. Ajuste avec les boutons du menu KICK.
- **Je n'ai pas compilé le firmware complet ni flashé le FM-1.** Il faut la toolchain JieLi (`scripts/bootstrap.sh`), ou la CI GitHub de ton fork.
- **Les tests moteur passent** (`sh tests/engine/run.sh`, 299 vérifications sur 299).
- **Les tests d'interface** (`tests/scenarios/`) citent encore les anciens noms (EARLY HC, INDUSTRIAL, MILLENNIUM, DOOMCORE). Ils sont à mettre à jour si tu les utilises.
- **La documentation** (`app/docs/MANUAL.md`, `docs/PRD.md`) garde les anciens noms.

## Compiler et installer

1. Tests du moteur, sans toolchain : `sh tests/engine/run.sh`
2. Firmware : `scripts/bootstrap.sh` une seule fois, puis `./build.sh`. Sur macOS, la toolchain tourne dans Docker ou OrbStack. Autre option : pousser sur la branche `loaf` de ton fork, la CI (`.github/workflows/loaf.yml`) produit le `.fwsc`.
3. Installer : `./build.sh flash`, ou l'installeur web dans Chrome ou Edge, FM-1 branché. Lis `docs/FLASHING.md` avant.

## Breaks pour le French touch et l'électro

La banque intégrée reste celle d'origine, à base d'Amen. Pour le French touch et l'électro, les breaks funk sont dans la bibliothèque du dépôt, pas dans la mémoire du FM-1 : DRUMMER 100 (Funky Drummer), HOT PANTS 115, APACHE 115 et THINK 114. Tu peux les envoyer depuis la page Breaks du site, qui accepte quelques breaks perso après la banque intégrée. Ce chemin n'est pas testé ici.

Ces breaks sont des extraits de disques commerciaux, pour un usage personnel (voir `breaks/README.md`).
