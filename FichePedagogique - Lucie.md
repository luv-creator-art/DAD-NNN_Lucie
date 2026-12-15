# Fiche Pédagogique


## Informations étudiante

- **Nom :** VALTON
- **Prénom :** Lucie

## Profil et connaissances

### Présentation personnelle

J'aimerais faire un master l'année prochaine. Je suis ouverte à différentes pratiques tant qu'elles ont un lien avec ce qu'on a fait en DAD. Et sur le long terme je ne sais pas encore où le vent me portera mais je suis prête à saisir n'importe quelle expérience enrichissante.

### Compétences

**CODE CRÉATIF**
 j'ai du mal à écrire seule les lignes de code nécessaires pour obtenir ce que je veux. En revanche quand j'ai un code HTML ou CSS sous les yeux je comprends à quoi correspondent les éléments, comment ils interagissent entre eux et comment les modifier pour atteindre mon objectif. Le JavaScript me paraît plus complexe.


**GIT ET VERSIONING**
c'est ma première fois sur GitHub mais j'ai vite compris le principe grâce aux explications. Ça m'a fait penser à Google Drive. 

**INTERACTIVITÉ ET RENDU TEMPS RÉEL**
nous en avions un peu vu en classe mais je ne l'ai jamais expérimenté dans mes projets. 

**INSTALLATION ET MISE EN ESPACE**
grâce aux différents bilans, workshops et rendus, je pense avoir acquis les bases nécessaires pour réaliser un accrochage propre. 

**PRÉSENTATION ET ARGUMENTATION**
j'ai pris l'habitude de préparer mon oral à l'avance pour être sûre de trouver mes mots et de ne pas oublier d'éléments importants. J'essaie quand même de me détacher le plus possible de mes notes et de formuler mes propres phrases pour que mon discours reste naturel. 

## Projets

### Projet 1 : Gribouillis GAN

#### Sujet du projet

- **Titre du projet :** Gribouillis GAN
- **Description du projet :**
  C'est un projet de recherche, une étude sur le gribouillis (que je défini comme un geste que l'on fait sans y penser pendant que notre attention est sur autre chose). J'ai d'abord récolté 70 gribouillis en classe avec un dispositif simple. Une personne joue au bonneteau (le jeu des gobelets et de la balle) et trace en continu sur une feuille sans lever le stylo. J'ai ensuite demandé à quatre LLM (ChatGPT, Copilot, Gemini, Meta AI) de « gribouiller » pour voir ce qu'elles comprennent de ce geste.
  Puis j'ai entraîné ma propre IA un DCGAN, de zéro et uniquement avec les 70 images pour observer ce qu'une machine retient d'une image quand elle n'a que ça pour apprendre. J'ai mené une série d'expériences (noir et blanc, taille des réseaux, vitesses d'apprentissage, résolution, DiffAugment, normalisation spectrale).
  

### Projet 2 : Gribouillis numérique

- **Titre du projet :** Gribouillis numérique (la souris qui gribouille)
- **Description du projet :**
  Je me suis rendue compte que je gribouille moins depuis que j'ai un ordinateur en classe. Par contre ma souris passe son temps à bouger sur l'écran et je me suis dit que son mouvement pouvait être un gribouillage. J'aimerais à l'aide d'un programme Python qui tourne en arrière-plan dans le terminal enregistrer les déplacements de la souris et les transformer en dessin. Une piste pour la suite et de le faire dessiner au traceur pour redonner une matérialité à ce gribouillis?

#### Thématiques de recherche

- **Thématiques que vous souhaitez explorer :** l'hybridation entre l'humain et le numérique ; l'analyse poussée d'un élément simple, voire absurde ; l'IA, pour comprendre comment elle est faite, quels sont ses enjeux et me positionner face à elle ; le dessin calligraphique ou corporel ; l'écriture asémique.

- **Pourquoi cette thématique vous intéresse-t-elle ?**
  Qu'est-ce que la machine retient et qu'est-ce qu'elle efface dans un jeu de données ? Je suis de plus en plus confrontée aux outils d'Intelligence Artficiel au quotidien et le cours de narration numérique est pour moi un prétexte pour expérimenter cet outil et en voir les limites. Je suis naturellement attirée par la typographie, l'écriture, ce qui en découle comme le gribouillis. Très vite l'idée m'est venue de confronter l'écriture manuscrite et le dessin à ces machines pour observer ce qui se passe entre les deux.

#### Outils et techniques

- **Outils utilisés :**
  - Python, PyTorch (pour entraîner le réseau de neurones), DCGAN-Pytorch (code de base d'ExplainingAI)
  - `pynput` (lire la souris), `Pillow` (dessiner les images)
  - VS Code, le terminal, GitHub Copilot et Claude Code (pour m'aider à construire, comprendre et modifier le code), Github
- **Techniques à maîtriser ou expérimenter :**
  - le deep learning et les réseaux génératifs (GAN) : entraîner un modèle de zéro sur un petit dataset ;
  - régler un entraînement : taille des réseaux, vitesses d'apprentissage, résolution, DiffAugment, normalisation spectrale ;
  - la programmation orientée objet en Python ;
  - les environnements virtuels Python (`.venv`).

#### Références artistiques

- **Argumentaire :**
  Les IA génératives sont entraînées sur des millions d'images et produisent des résultats lisses et moyens. Mon projet prend le chemin inverse avec un tout petit dataset qui est fait à la main sur un geste et dessin bien humain pas propre. Avec seulement 70 images on voit tout ce que la machine fait. Elle apprend d'abord que  c'est un trait vertical au centre, elle répète des motifs... Ses erreurs deviennent aussi intéressantes que ses réussites. Comme Anna Ridler, je considère le dataset comme un travail à part entière je souhaite le montrer à côté des images générées. Le passage de l'original à la version numérisée fait partie du propos puisque la machine ne voit jamais le vrai geste seulement sa version scannée. Le projet 2 retourne la question même sans stylo nous continuons de gribouiller et c'est l'ordinateur qui garde la trace de ce geste.

- **Références :**
  - **Anna Ridler**, *Mosaic Virus* (2018), *Myriad (Tulips)* : elle expose son dataset (des photos de tulipes) comme une œuvre, à côté des images générées par son GAN.
  - **Aby Warburg**, *Atlas Mnemosyne* : des panneaux où l'on rapproche des images pour faire apparaître des liens, ce qui m'a inspiré pour l'accrochage.
  - **Vera Molnar** : le dessin et l'écriture produits par un programme.
  - **Jean Tinguely**, *Méta-matics* (machines à dessiner) : la machine qui gribouille.
  - **Evan Roth**, *Graffiti Analysis* : le geste du graffeur enregistré et transformé en données.
  - **Claude Closky**
  - **Google Quick, Draw!** et les **captchas** : des datasets récoltés à travers un jeu, comme ma récolte avec le bonneteau.
  - *Du gribouillis au dessin* ; *Neurones et intelligence simulée* (E+K) ; cours de théorie des médias.

## Actions

### Accrochage de rendu

Accrochage du **11/12/2026**. Plan de mise en espace :

<img src="img/accrochage2.jpeg" alt="Plan d'accrochage sur un seul mur" width="400"> <img src="img/accrochage1.jpeg" alt="Plan d'accrochage en angle" width="400">

1. **Le dataset** les 70 gribouillis récoltés en grille sur un panneau noir 
2. **Les étapes d'apprentissage**  les images du DCGAN, du bruit au trait dans l'ordre de l'entraînement
3. **Les gribouillis générés** imprimés en grand
4. **La souris qui gribouille** programme qui tourne en direct sur un ordinateur 
5. **La table de recherche** les originaux sur papier, références, les schémas, les essais ratés

 J'ai fait deux versions du plan une en angle et une sur un seul mur pour m'adapter à l'emplacement.

#### Montage de l'accrochage

<img src="img/creationaccrochage.jpeg" alt="Montage de l'accrochage" width="500">

#### L'accrochage final

<img src="img/accrochage3.jpeg" alt="Accrochage final" width="400"> <img src="img/accrochage4.jpeg" alt="Accrochage final" width="400">
<img src="img/accrochage5.jpeg" alt="Accrochage final" width="400"> 
<img src="img/accrochage7.jpeg" alt="Accrochage final" width="400"> <img src="img/accrochage6.jpeg" alt="Accrochage final" width="400">

#### Vidéo de l'accrochage

https://github.com/user-attachments/assets/9f7a3def-18c3-49a1-afcb-4df404d1d809

## Planification


- **23-24/11 :** définition du sujet, références, première récolte de gribouillis (bonneteau)
- **25/11 :** test des LLM grand public (ChatGPT, Copilot, Gemini, Meta AI) ; choix d'entraîner un DCGAN de zéro pas un LoRA
- **27-28/11 :** installation de Python et PyTorch, compréhension du code DCGAN, récolte de 40 nouveaux gribouillis, préparation du dataset (70 images)
- **30/11 :** premiers entraînements, passage en noir et blanc, réglage des réseaux et des vitesses d'apprentissage
- **01/12 :** théorie des GAN, montée en résolution (128 px, essai en 1024 px)
- **02/12 :** présentation du projet à la classe
- **04/12 :** début du projet 2 : le programme de la souris qui gribouille
- **07/12 :** plans d'accrochage, correction du programme de la souris
- **08/12 :** DiffAugment, normalisation spectrale, 256 px
- **10/12 :** test écrit de code
- **11/12 :** accrochage de rendu

