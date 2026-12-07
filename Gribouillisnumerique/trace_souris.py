# il faut commencer par appeler les outils nécessaires 
import time                        # outil pour gérer le temps 
from datetime import datetime      # outil pour connaitre la date et l'heure (afin de nommer les images)
from pynput import mouse           # outil pour lire la position de la souris
from PIL import Image, ImageDraw   # outil pour dessiner l'image


# variables
INTERVALLE = 0.02            # on regarde la position de la souris toutes les 0,02 s
SAUVEGARDE_AUTO = 1500       # on enregistre l'image tous les 1500 tours (~30 s) car 1500 * 0,02 = 30 (un tour est regarder la position, noter si elle a bougé, attendre 0,02s puis recommencer)
DUREE_MAX = 0                # combien de temps le programme tourne avant de s'arreter seul (0 = pas de limite, 3600 = 1h...)
NOM_FICHIER = "trace_souris" # début du nom de l'image enregistrée
EPAISSEUR = 2                # épaisseur du trait
MARGE = 20                   # marge blanche autour du dessin


# classes
class Point:                      # un point = une position de la souris.
    def __init__(self, x, y):     # fabrique un nouveau point et range x et y dans les attributs
        self.x = x
        self.y = y

    def est_pareil(self, autre):  # compare le point crée avec un autre pour savoir si ils sont au même endroit 
        return self.x == autre.x and self.y == autre.y


class Trace:                                     # liste de tous les points 
    def __init__(self):                          # fabrique une nouvelle trace vide au depart 
        self.points = []        

    def ajouter(self, point):                    # ajoute un point à la trace si il est différent du dernier point ajouté
        if len(self.points) == 0:                # si le point est le premier, on l'ajoute et on renvoie true pour dire qu'il a été ajouté
            self.points.append(point)        
            return True
        elif point.est_pareil(self.points[-1]):  # sinon s le point est le meme que le dernier ajouté, on ne le met pas et on renvoie false pour dire qu'il n'a pas été ajouté
            return False
        else:                                    # si le point est different du dernier ajouté, on l'ajoute et on renvoie true
            self.points.append(point)
            return True 

    def nom_fichier(self):                       # nom de fichier par defaut à enregistrer 
        return NOM_FICHIER + ".png"

    def dessiner(self):                          # tranforme la liste de point en image et enregistre dans un fichier
        if len(self.points) < 2:                 # si il n'y a pas assez de points pour dessiner on en fait rien et met dans le terminal pas assez de points....
            print("Pas assez de points pour dessiner.")
            return

        # fonctions anonymes (utilisées une fois) pour trouver les bords du dessin
        gauche = min(self.points, key=lambda p: p.x).x
        droite = max(self.points, key=lambda p: p.x).x
        haut = min(self.points, key=lambda p: p.y).y
        bas = max(self.points, key=lambda p: p.y).y

        # variables locales pour la taille de l'image  ex: largeur = distance entre droite et gauche + 2 marges 
        largeur = int(droite - gauche) + 2 * MARGE 
        hauteur = int(bas - haut) + 2 * MARGE

        # on appelle des fonctions de Pillow elles fabriquent des objets et on les range dans des variables (image et crayon)
        image = Image.new("RGB", (largeur, hauteur), "white")  
        crayon = ImageDraw.Draw(image)

        # boucle pour relier les points entre eux
        for i in range(1, len(self.points)): # pour chaque point de la trace (sauf le premier) 
            
            avant = self.points[i - 1]       # le point avant est le point précédent dans la liste
            apres = self.points[i]           # le point après est le point actuel dans la liste

            # on recale les positions sur la feuille : on les mesure depuis le coin de l'image recadrée, + la marge
            x1 = avant.x - gauche + MARGE
            y1 = avant.y - haut + MARGE
            x2 = apres.x - gauche + MARGE
            y2 = apres.y - haut + MARGE

            crayon.line((x1, y1, x2, y2), fill="black", width=EPAISSEUR)   # on trace un trait noir entre le point d'avant et le point actuel

        nom_fichier = self.nom_fichier()
        image.save(nom_fichier)                  # on enregistre l'image avec le nom donné par nom_fichier()
        print("Image enregistrée :", nom_fichier, "-", len(self.points), "points")   # message dans le terminal


# héritage : TraceDatee est une Trace (elle a tout ce qu'a une Trace : la liste de points, ajouter, dessiner...)
# polymorphisme : elle a sa propre version de nom_fichier, qui ajoute la date au nom de l'image
class TraceDatee(Trace):                         # (Trace) entre parenthèses = TraceDatee hérite de Trace
    def __init__(self):                          # fabrique une nouvelle trace datée
        super().__init__()                       # on fabrique d'abord une trace normale (liste de points vide)
        self.debut = datetime.now().strftime("%Y-%m-%d_%Hh%M%S_%f")
        self.numero_image = 0

    def nom_fichier(self):                       # remplace le nom de fichier par défaut : ajoute la date pour ne jamais écraser une ancienne image
        self.numero_image += 1
        return NOM_FICHIER + "_" + self.debut + "_" + str(self.numero_image) + ".png"


# fonctions

def lire_position(souris):                       # lit la position de la souris et la renvoie sous forme de point
    x, y = souris.position                       # souris.position donne deux nombres : x et y
    return Point(x, y)                           # on fabrique un point avec ces deux nombres et on le renvoie


def doit_arreter(debut):                         # dit si le programme doit s'arrêter (True) ou continuer (False)
    if DUREE_MAX == 0:                           # si DUREE_MAX vaut 0, il n'y a pas de limite : on ne s'arrête jamais tout seul
        return False
    return time.time() - debut > DUREE_MAX       # sinon : est-ce que le temps écoulé (maintenant - début) dépasse la durée max ?


def enregistrer(trace):                          # demande à la trace de se dessiner et de s'enregistrer en image
    trace.dessiner()


def lancer():                                    # la fonction principale : c'est elle qui fait tourner tout le programme
    souris = mouse.Controller()                  # on se connecte à la souris de l'ordinateur
    trace = TraceDatee()                         # on fabrique une nouvelle trace vide (avec la date)
    debut = time.time()                          # on note l'heure de départ (pour DUREE_MAX)
    tours = 0                                    # compteur de tours, à 0 au départ
    print("Enregistrement en cours... Utilise ton ordinateur normalement.")
    print("Pour arrêter : Ctrl + C dans ce terminal.")

    try:                                         # "essaie" de faire tourner la boucle ; si on fait Ctrl + C, on saute directement à "except"
        while True:                              # boucle infinie : elle tourne tant qu'on ne l'arrête pas
            tours = tours + 1                    # un tour de plus

            if doit_arreter(debut):              # si la durée max est atteinte...
                print("Durée maximum atteinte.")
                break                            # ...on sort de la boucle

            if tours % SAUVEGARDE_AUTO == 0:     # tous les 1500 tours (% = reste de la division : 0 quand c'est un multiple de 1500)
                enregistrer(trace)               # on enregistre l'image, au cas où le programme planterait
                trace.points.clear()             # on repart avec un dessin neuf pour les 30 prochaines secondes

            time.sleep(INTERVALLE)               # on attend 0,02 s
            nouveau = trace.ajouter(lire_position(souris))   # on lit la souris et on essaie d'ajouter le point : True si ajouté, False sinon

            if not nouveau:                      # si le point n'a pas été ajouté (la souris n'a pas bougé)...
                continue                         # ...on passe directement au tour suivant

            if len(trace.points) % 500 == 0:     # tous les 500 points enregistrés...
                print(len(trace.points), "points enregistrés")   # ...on affiche un message dans le terminal

    except KeyboardInterrupt:                    # quand on fait Ctrl + C, Python arrive ici au lieu de planter
        print("\nArrêt demandé.")                # \n = saut de ligne

    enregistrer(trace)                           # à la fin (Ctrl + C ou durée max), on enregistre l'image finale


# le programme démarre ici : quand on tape "python trace_souris.py", Python lance la fonction lancer()
if __name__ == "__main__":
    lancer()