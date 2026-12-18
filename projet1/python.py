#UN JEU SIMPLE POUR DEVINER UN NOMBRE 

import random  #le mot magique pour importer l'aléatoire en python

nombre_secret = random.randint(1,100) #Je viens de dire à l'ordinateur de choisir un nombre entre 1 et 100

nombre = 0
tentatives = 0
tentatives_max = 8

print("__BIENVENUE DANS LA TETE DE YANNICK__")
print("imagine le nombre que j'ai dans la tete")

#  La boucle TANT QUE le joueur n'a pas trouvé et les tentatives maximum non atteint 
while nombre != nombre_secret and tentatives < tentatives_max:
    nombre = int(input("Donner un nombre:"))
    tentatives += 1 
    if nombre < nombre_secret  :
        print("PLUS GRAND")
    elif nombre > nombre_secret :
        print("plus petit")
    else:
        print(f"BRAVO t'as trouvé en {tentatives} tentatives")

if nombre != nombre_secret :
    print("vous avez perdu")