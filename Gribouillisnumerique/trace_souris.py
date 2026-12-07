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

            x1 = avant.x - gauche + MARGE    # 
            y1 = avant.y - haut + MARGE
            x2 = apres.x - gauche + MARGE
            y2 = apres.y - haut + MARGE

            crayon.line((x1, y1, x2, y2), fill="black", width=EPAISSEUR)

        image.save(self.nom_fichier())
        print("Image enregistrée :", self.nom_fichier(), "-", len(self.points), "points")


# HÉRITAGE (bonus) : TraceDatee a tout ce qu'a une Trace,
# mais POLYMORPHISME : elle donne un autre nom à son fichier (avec la date).
class TraceDatee(Trace):
    def __init__(self):
        super().__init__()
        self.debut = datetime.now().strftime("%Y-%m-%d_%Hh%M")

    def nom_fichier(self):
        return NOM_FICHIER + "_" + self.debut + ".png"


# ---------- 5. FONCTIONS ----------

def lire_position(souris):
    """Fonction avec un paramètre et une valeur de retour."""
    x, y = souris.position
    return Point(x, y)


def doit_arreter(debut):
    """Renvoie True si la durée maximum est dépassée."""
    if DUREE_MAX == 0:
        return False
    return time.time() - debut > DUREE_MAX


def enregistrer(trace):
    trace.dessiner()


def lancer():
    souris = mouse.Controller()
    trace = TraceDatee()
    debut = time.time()
    tours = 0
    print("Enregistrement en cours... Utilise ton ordinateur normalement.")
    print("Pour arrêter : Ctrl + C dans ce terminal.")

    try:
        # 3. BOUCLE WHILE : tourne tant qu'on ne l'arrête pas
        while True:
            tours = tours + 1

            # 3. BREAK : on sort de la boucle si la durée max est atteinte
            if doit_arreter(debut):
                print("Durée maximum atteinte.")
                break

            # Sauvegarde automatique de temps en temps (% = reste de la division)
            if tours % SAUVEGARDE_AUTO == 0:
                enregistrer(trace)

            time.sleep(INTERVALLE)
            nouveau = trace.ajouter(lire_position(souris))

            # 3. CONTINUE : si la souris n'a pas bougé, on passe au tour suivant
            if not nouveau:
                continue

            # Ce message ne s'affiche que quand la souris a bougé
            if len(trace.points) % 500 == 0:
                print(len(trace.points), "points enregistrés")

    except KeyboardInterrupt:
        # Ctrl + C arrive ici
        print("\nArrêt demandé.")

    enregistrer(trace)


# Le programme démarre ici
if __name__ == "__main__":
    lancer()
