# Projet Nouvelles Narrations Numériques

## Gribouillis

### 30/11/2026 
J'ai commencé par lancer l'entraînement 

<img src="img/30Nov_entrainement.png" alt="Logo Markdown" width="400">

Chaque planche contient 100 gribouillis inventés, chaque dessin est crée à partir de 100 nombres tirés au hasard.
J'observe que le faussaire à appris rapidement que c'est un trait vertical au centre sur fond clair, mais il met presque que du vertical étant donné qu'il y en a beaucoup dans mon dataset, l'ia met un peu de temps à comprendre qu'il faut passer en noir et blanc et c'est flou.

<img src="DCGAN-Pytorch/task_gribouillis/samples/0.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/1.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/2.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/3.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/4.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/5.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/6.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/7.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/8.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/9.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/10.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/11.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/12.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/13.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/14.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/15.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/16.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/17.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/18.png" alt="Logo Markdown" width="400">
<img src="DCGAN-Pytorch/task_gribouillis/samples/19.png" alt="Logo Markdown" width="400">

je vais faire des petits ajustements tel que mettre en noir et blanc, entrainer plus longtemps pour que le faussaire s'améliore et varier les dessins pour pas que ce soit toujours vertical

### 28/11/2026

J'ai résumé à quoi servent tous les éléments DCGAN-Pytorch que j'ai téléchargé sur le Github de akansh12 pour bien comprendre comment marche le tout. 

<img src="img/DCGAN_explication.jpeg" alt="Logo Markdown" width="300">

<img src="img/agrandissement.png" alt="Logo Markdown" width="400">

<img src="img/DCGAN_Schema.jpg" alt="Logo Markdown" width="400">

Ensuite j'ai recadré l'ensemble de mes images de gribouillis pour qu'il n'y ai pas trop de vide et je les ai mise dans data. Puis j'ai fait la fiche de configuration en reprenant la base de la config celeb.

<img src="img/ficheconfiggribouillis.png" alt="Logo Markdown" width="400">


### 27/11/2026

Je commece par me renseigner sur les GAN en suivant la vidéo 
Pour expliquer ce que c'est : https://www.tensorflow.org/tutorials/generative/dcgan?hl=fr

--> Les réseaux antagonistes génératifs (GAN) sont deux modèles sont formés simultanément par un processus contradictoire. Un générateur ("l'artiste") apprend à créer des images qui semblent réelles, tandis qu'un discriminateur ("le critique d'art") apprend à distinguer les vraies images des fausses.
Au cours de l'entraînement, le générateur s'améliore progressivement pour créer des images qui semblent réelles, tandis que le discriminateur s'améliore pour les différencier. Le processus atteint l'équilibre lorsque le discriminateur ne peut plus distinguer les images réelles des fausses.

J'ai dans le terminal de vscode installé Python et Git, puis j'ai récupéré le code du tutoriel (DCGAN-Pytorch d'ExplainingAI) dans son github à lui: https://github.com/explainingai-code/DCGAN-Pytorch/tree/main 

et je l'ai mis dans mon dossier GitHub. J'ai préparé un environnement (un dossier .venv) pour que tout ce que j'installe reste dans cette boite et installé PyTorch qui est un outil qui sert à entraîner et fabriquer mon IA (Outil crée par metaIA) pour m'eviter de faire les calculs moi meme . 

<img src="img/27Nov_terminalGAN_1.png" alt="Logo Markdown" width="400">
<img src="img/27Nov_terminalGAN_2.png" alt="Logo Markdown" width="400">
<img src="img/27Nov_terminalGAN_3.png" alt="Logo Markdown" width="400">

ma prochaine étape est d'adapter le code de la vidéo pour lire mes propres images au lieu des chiffres et lancer le premier entraînement. Je pourrai ensuite comparer les gribouillis inventés par mon IA avec ceux de ChatGPT, Copilot, Gemini et Meta AI, et avec les vrais

J'ai également complété ma base de données avec de nouveaux gribouillages j'en ai récolté 40 en gardant la même méthode du bonneteau. 

<img src="img/27Nov_chaeryoung_gribouillis.jpg" alt="Logo Markdown" width="500">
<img src="img/27Nov_margot_gribouillis.jpg" alt="Logo Markdown" width="500">
<img src="img/27Nov_seryoung_gribouillis.jpg" alt="Logo Markdown" width="500">
<img src="img/27Nov_sonia_gribouillis.jpg" alt="Logo Markdown" width="500">

### 25/11/2026

tester si une ia ça gribouille : J'ai testé avec 
prompt : Génère une image d'un gribouillis au stylo noir sur fond blanc.   un autre x en boucle 
sur chatgpt, copilot, gemini, meta ia 

![Logo Markdown](img/chatgpt_gribouillis.jpg)
chatgpt
![Logo Markdown](img/copilot_gribouillis.jpg)
copilot

Les deux ia chatgpt et Copilot Fond blanc pur, trait d'une épaisseur régulière, sans aucune variation de pression. Ce sont surtout de grandes boucles ovales et horizontales, qui s'emmêlent au centre et finissent par une petite « queue ». dessin pas realiste comme à l'ordinateur 

![Logo Markdown](img/gemini_gribouillis.jpg)
gemini
Papier realiste avec des plis et du grain, style encre de stylo bille, trait qui s'épaissit et s'éclaircit, sorte de symetrie et le stylo se lève. dessin réaliste, mais plus chargé. 
![Logo Markdown](img/metaia_gribouillis.jpg)
meta ia
comme gemini (traits séparés, pression variable, grain du papier), mais très chargé, gribouilli differents à chaque fois, certaines images ajoutent des symboles reconnaissables comme un cœur, une maison ou une étoile.

entrainer sur ma base 
je pense entrainer 
quel modele? quel data set? tag annoter avec des concepts comment j'annote 

après renseignement j'aimerais entrainer une ia qui part de 0 et uniquement avec mes images, pas partir d'une qui est deja entrainée et l'afffiner. 
Pour cela j'ai trouvé un lien d'un tutoriel pour un DCGAN (Deep Convolutional Generative Adversarial Network) <https://youtu.be/672YP9k6Xws> je commence à me renseigner 

Pour une potentielle V2 :Je viens de penser que je gribouille moins depuis que j'ai un ordi en classe. en revanche meme si je ne fais rien de particulier ma souris passe son temps à bouger sur l'ecran, un gribouillage virtuel ? mon but serait alors de recolter les gribouillis virtuels en faisant un programme qui dessine le mouvement de la souris ? 

### 24/11/2026

**Ce que j'ai fait-->** Première récolte de gribouillis en classe. J'ai voulu mettre en place un dispositif simple me permettant de commencer rapidement à établir une base. Un·e camarade joue au bonneteau (jeu des gobeet /balle) pendant qu'il ou elle trace en continu sur une feuille, sans lever le stylo pendant 10 manches avec une difficulté croissante (vitesse). 

**Observations :** Le jeu influence fortement le trait les joueur·euse·s reproduisent le mouvement de la balle et des gobelets avec leur main. Le tracé est guidé par ce que l'œil suit et surtout comme aide pour trouver la balle. Je garde cette série comme un premier test

L'activité est trop présente visuellement, trop difficile et trop courte. Il faudrait une activité plus passive et plus longue qui occupe l'attention sans imposer un mouvement.

**Prochaine étape :** Tester d'autres activités 
Comparer les séries entre elles.

<img src="img/24Nov_1.jpeg" alt="Logo Markdown" width="300">
<img src="img/24Nov_nolan_gribouillis.jpg" alt="Logo Markdown" width="500">
<img src="img/24Nov_thalie_gribouillis.jpg" alt="Logo Markdown" width="500">
<img src="img/24Nov_robin_gribouillis.jpg" alt="Logo Markdown" width="500">

### 23/11
-Def Gribouillis synonyme Sténographie Écriture asémique Gribouillage Graphe Griffonner 
CNRT

-Site qui récolte —> Cours Théorie des médias Étudiants machine Learning caché sous forme de jeu ?
Ex: Captcha, quick draw google
——> RECOLTE RADICALE 

système de récolte simple pour tous : ?  
sujet qu'est ce que je dis
data set interressant par la quantité gribouilli **pratique commune **

Lora 

Reconnaitre forme IA et écriture => faible 

On en fait quoi après ? 
Enjeux ? 

1. Objet que je récolte, trouver les définitions connu, et ma def
2. Qui en a parlé, ce qui existe et a été fait 
3. Récolter, journal de bord, annoter les récoltes jours dates…
4. Classification, reconnaissance ranger
5. On en fait quoi ?
Objet ? Machine à gribouiller ? 

ATTENTION : notion de code basique à incorporer 

Pour le moment ref qu’on m’a donné, élément que je dois consulter ou ref liées 
- Cours théorie des médias
- Vera Molnar Écriture 
- Claude Closky
- Evan Roth Graffiti 
- Neurones et intelligence simulées E+K
- An anthology of Asemic Handwriting Tim Gaze et Michael Jacobson
- Du gribouillis au dessin 
- Machine à dessiner Jean Tinguely 

Prendre position par rapport au ref comment elles ont impacté mon travail 
