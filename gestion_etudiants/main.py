
filieres = ("GELO", "SRT", "DevWeb")
print("Filières disponibles :", filieres)
print("Nombre de filières :", len(filieres))

matricules_existants = []

matricule = input("Matricule : ")
nom = input("Nom : ")
prenom = input("Prénom : ")
age_saisi = input("Âge : ")
filiere = input("Filière : ")

age = int(age_saisi)

if age < 16:
    print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
elif matricule in matricules_existants:
    print("Erreur : ce matricule existe déjà.")
elif filiere not in filieres:
    print("Erreur : cette filière n'existe pas.")
else:
    matricules_existants.append(matricule)
    print("Étudiant enregistré avec succès !")

    print("========================================")
    print("          RÉSUMÉ DE L'ÉTUDIANT")
    print("========================================")
    print("Matricule :", matricule)
    print("Nom       :", nom)
    print("Prénom    :", prenom)
    print("Âge       :", age, "ans")
    print("Filière   :", filiere)
    print("========================================")

choix = ""

while choix != "7":
        print("========================================")
        print("          GESTION DES ETUDIANTS")
        print("========================================")
        print("1. Ajouter un étudiant")
        print("2. Afficher les étudiants")
        print("3. Rechercher un étudiant")
        print("4. Enregistrer les notes")
        print("5. Afficher le bulletin d'un étudiant")
        print("6. Afficher les statistiques")
        print("7. Quitter")
        print("========================================")
        choix = input("Votre choix : ")

        if choix == "1":
                print("Ajouter un étudiant : bientôt disponible")
        elif choix == "2":
                print("Afficher les étudiants : bientôt disponible")
         elif choix == "3":
                print("Rechercher un étudiant : bientôt disponible")
          elif choix == "4":
                print("Enregistrer les notes : bientôt disponible")
          elif choix == "5":
                print("Afficher le bulletin : bientôt disponible")
          elif choix == "6":
                print("Afficher les statistiques : bientôt disponible")
          elif choix == "7":
                print("Au revoir !")
          else:
                print("Choix invalide, tape un chiffre de 1 à 7.") 

etudiant = {
    "matricule": matricule,
    "nom": nom,
    "prenom": prenom,
    "age": age,
    "filiere": filiere
}
print(etudiant)
