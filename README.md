# DAD-NNN Lucie VALTON

**Nouvelles Narrations Numériques, ESAD 3ème année, 2026-2027**


<img src="DCGAN-Pytorch/task_gribouillis_nb_256/samples/313.png" alt="Gribouillis généré par mon DCGAN en 256 px" width="250"> <img src="img/27Nov_margot_gribouillis.jpg" alt="Gribouillis récolté sur papier" width="250"> <img src="Gribouillisnumerique/trace_souris_2026-12-11_11h0006_963991_8.png" alt="Gribouillis de souris" width="250">


## Où trouver quoi

- La [fiche pédagogique](FichePedagogique%20-%20Lucie.md) présente mon profil, mes compétences, mes projets, mes références, l'accrochage et mon planning.
- Le [journal de bord](MonProjetRecherches%20-%20Lucie.md) contient une entrée par jour de cours, la plus récente en haut. On y trouve le détail de chaque expérience avec les images.
- Le dossier [`DCGAN-Pytorch/`](DCGAN-Pytorch/) contient le code et les résultats du projet 1.
- Le dossier [`Gribouillisnumerique/`](Gribouillisnumerique/) contient le code et les résultats du projet 2.
- Le dossier [`img/`](img/) rassemble les photos, captures et schémas utilisés dans le journal et la fiche.

## Projet 1 : Gribouillis GAN


### Mes expériences

- **Premier essai** ([`task_gribouillis`](DCGAN-Pytorch/task_gribouillis/samples/)) : en couleur et en 64 px, le générateur a vite compris que c'est un trait vertical au centre, mais il ne fait presque que ça et c'est flou.
- **Noir et blanc** ([`task_gribouillis_nb`](DCGAN-Pytorch/task_gribouillis_nb/samples/)) : après 1000 tours, les gribouillis sont grisés et fouillis.
- **Tests 1 et 2** ([`test1`](DCGAN-Pytorch/task_gribouillis_nb_test1/samples/), [`test2`](DCGAN-Pytorch/task_gribouillis_nb_test2/samples/)) : avec l'aide de Copilot, j'ai réduit la taille des réseaux puis ralenti le détective, qui devenait trop fort. Les traits varient davantage mais restent surtout verticaux.
- **128 px** ([`task_gribouillis_nb_imageseule`](DCGAN-Pytorch/task_gribouillis_nb_imageseule/samples/)) : l'augmentation de taille fonctionne, mais 128 px reste petit.
- **1024 px** ([`task_gribouillis_nb_1024`](DCGAN-Pytorch/task_gribouillis_nb_1024/samples/)) : ça ne marche pas, c'est trop grand pour seulement 70 images.
- **DiffAugment** ([`task_gribouillis_nb_128_diffaug`](DCGAN-Pytorch/task_gribouillis_nb_128_diffaug/samples/)) : avec l'aide de Claude Code, j'ai modifié un peu les images au hasard pour que le détective ne les apprenne pas par cœur. Les résultats sont plus variés mais les traits ne sont pas précis.
- **Normalisation spectrale** ([`task_gribouillis_nb_128_sn`](DCGAN-Pytorch/task_gribouillis_nb_128_sn/samples/)) : c'est une autre façon d'empêcher le détective de devenir trop fort. Le générateur reprend des motifs, des points par exemple.
- **256 px** ([`task_gribouillis_nb_256`](DCGAN-Pytorch/task_gribouillis_nb_256/samples/)) : c'est mon meilleur résultat, le trait est plus précis.

Le [README du dossier DCGAN-Pytorch](DCGAN-Pytorch/README.md) explique ce que j'ai modifié dans le code et comment lancer un entraînement.

## Projet 2 : Gribouillis numérique

Je me suis rendue compte que je gribouille moins depuis que j'ai un ordinateur en classe. Par contre ma souris passe son temps à bouger sur l'écran et je me suis dit que son mouvement pouvait être un gribouillage.

J'ai écrit le programme [`trace_souris.py`](Gribouillisnumerique/trace_souris.py) en Python. Il tourne en arrière-plan dans le terminal pendant qu'on utilise son ordinateur normalement. Il enregistre les déplacements de la souris et les transforme en dessin, avec une nouvelle image toutes les 30 secondes. Une piste pour la suite serait de le faire dessiner au traceur pour redonner une matérialité à ce gribouillis.

Le [README du dossier Gribouillisnumerique](Gribouillisnumerique/README.md) explique comment lancer le programme et comment fonctionne le code.


## Organisation du repo

```
DAD-NNN_Lucie/
├── README.md                       ← cette page
├── FichePedagogique - Lucie.md     ← fiche pédagogique
├── MonProjetRecherches - Lucie.md  ← journal de bord
├── img/                            ← photos, captures et schémas
├── DCGAN-Pytorch/                  ← projet 1 : le DCGAN qui gribouille
│   ├── config/                     ← réglages de chaque expérience
│   ├── data/gribouillis/           ← dataset (70 gribouillis)
│   ├── model/                      ← le générateur et le discriminateur
│   ├── tools/train.py              ← script d'entraînement
│   └── task_gribouillis_*/samples/ ← images produites par chaque expérience
└── Gribouillisnumerique/           ← projet 2 : la souris qui gribouille
    ├── trace_souris.py             ← mon programme
    └── trace_souris_*.png          ← gribouillis de souris récoltés
```
