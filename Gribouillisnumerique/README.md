# Projet 2 : Gribouillis numérique

 Ce programme enregistre ses déplacements **en arrière-plan**, pendant que l'on utilise son ordinateur normalement, et les transforme en dessin.

<img src="trace_souris_2026-12-11_11h0006_963991_8.png" alt="Gribouillis de souris" width="300"> <img src="trace_souris_2026-12-07_16h0307_623575_2.png" alt="Gribouillis de souris" width="300">

## Lancer le programme

Le programme tourne dans le **terminal**, et pas dans le navigateur : une page web n'enregistre la souris que lorsqu'on est dessus.

```bash
cd Gribouillisnumerique
python3 -m venv .venv          # à faire une seule fois : crée l'environnement de travail
source .venv/bin/activate      # active l'environnement
pip install pynput pillow      # à faire une seule fois : installe les deux outils
python trace_souris.py         # lance l'enregistrement
```

- Une image est enregistrée automatiquement **toutes les 30 secondes**, puis le dessin repart de zéro.
- Pour arrêter : **Ctrl + C**. La dernière image est alors enregistrée.
- Chaque image porte la date et un numéro (`trace_souris_2026-12-11_11h0006_963991_1.png`), donc elle n'en écrase jamais une autre.
- Sur Mac, il faut autoriser le Terminal dans *Réglages Système → Confidentialité et sécurité → Accessibilité* pour qu'il puisse lire la souris.

<img src="../img/lancementtracesouris.png" alt="Lancement dans le terminal" width="400">

## Réglages

Ils sont en haut de [`trace_souris.py`](trace_souris.py) :

| Variable | Rôle | Valeur |
|---|---|---|
| `INTERVALLE` | Délai entre deux lectures de la position de la souris | 0,02 s |
| `SAUVEGARDE_AUTO` | Nombre de tours avant d'enregistrer une image | 1500 (soit environ 30 s) |
| `DUREE_MAX` | Arrêt automatique après X secondes | 0 = jamais |
| `EPAISSEUR` | Épaisseur du trait | 2 |
| `MARGE` | Marge blanche autour du dessin | 20 |

## Comment le code fonctionne

| Notion | Où dans le code |
|---|---|
| Variables et types | Réglages en haut (nombres, texte), variables locales `largeur` et `hauteur` dans `dessiner()` |
| Conditions `if / elif / else` | `Trace.ajouter()` : n'ajoute pas un point si la souris n'a pas bougé |
| Opérateurs logiques et de comparaison | `est_pareil()` (`and`, `==`), `doit_arreter()` (`>`), `tours % SAUVEGARDE_AUTO == 0` |
| Boucle `while` + `break` / `continue` | `lancer()` : boucle principale, arrêt quand la durée max est atteinte, tour sauté si la souris ne bouge pas |
| Boucle `for` | `dessiner()` : relie chaque point au précédent |
| Listes | `self.points` : ajout (`append`), dernier élément (`[-1]`), vidage (`clear`) |
| Fonctions avec paramètres et retour | `lire_position(souris)` renvoie un `Point`, `doit_arreter(debut)` renvoie `True` ou `False` |
| Fonctions anonymes | `lambda p: p.x` pour trouver les bords du dessin |
| Classes et objets | `Point`, `Trace` |
| **Bonus** : héritage et polymorphisme | `TraceDatee(Trace)` hérite de `Trace` et redéfinit `nom_fichier()` pour ajouter la date |

## Problème rencontré

Au début, toutes les images avaient le même nom et se remplaçaient les unes les autres. J'ai créé la classe `TraceDatee`, qui ajoute la date et un numéro au nom de fichier. Voir le [journal du 07/12](../MonProjetRecherches%20-%20Lucie.md#07122026).

## Documentation utilisée

- [Pillow ImageDraw](https://pillow.readthedocs.io/en/stable/reference/ImageDraw.html) : pour dessiner l'image
- [pynput mouse](https://pynput.readthedocs.io/en/stable/mouse.html) : pour lire la position de la souris
- [Environnements virtuels Python](https://docs.python.org/fr/3/tutorial/venv.html)
