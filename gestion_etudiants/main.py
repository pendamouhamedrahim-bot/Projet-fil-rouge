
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
        etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere
    }
    etudiants.append(etudiant)
    print("Nombre total d'étudiants :", len(etudiants))        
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
                nombre = int(input("Combien d'étudiants à ajouter ? "))
            for i in range(nombre):
                print("--- Étudiant", i + 1, "---")
            matricule = input("Matricule : ")
            nom = input("Nom : ")
            prenom = input("Prénom : ")
            age = int(input("Âge : "))
            filiere = input("Filière : ")
            if age < 16:
                print("Erreur : l'âge doit être >= 16 ans.")
            elif matricule in matricules_existants:
                print("Erreur : ce matricule existe déjà.")
            elif filiere not in filieres:
                print("Erreur : cette filière n'existe pas.")
            else:
                matricules_existants.append(matricule)
                etudiants.append({
                    "matricule": matricule,
                    "nom": nom,
                    "prenom": prenom,
                    "age": age,
                    "filiere": filiere
                })
                print("Étudiant enregistré !")
             elif choix == "2":
        critere = input("Trier par (nom/age) ou Entrée pour ne pas trier : ")
            if critere == "nom" or critere == "age":
            for i in range(len(etudiants)):
                for j in range(len(etudiants) - 1 - i):
             if etudiants[j][critere] > etudiants[j + 1][critere]:
                        temp = etudiants[j]
                        etudiants[j] = etudiants[j + 1]
                        etudiants[j + 1] = temp
            if len(etudiants) == 0:
                    print("Aucun étudiant enregistré.")
            else:
                for e in etudiants:
                    print(e["matricule"], "-", e["nom"], e["prenom"], "-", e["age"], "ans -", e["filiere"])
                    print("Nombre total d'étudiants :", len(etudiants))
            elif choix == "3":
                    print("1. Par matricule")
        print("2. Par indice")
        mode = input("Votre choix : ")
            if mode == "1":
            recherche = input("Matricule : ")
            trouve = False
            for e in etudiants:
            if e["matricule"] == recherche:
                    print(e)
                    print("Appartient à la liste :", e in etudiants)
                    trouve = True
            if not trouve:
                print("Aucun étudiant avec ce matricule.")
            elif mode == "2":
            indice = int(input("Indice : "))
            if 0 <= indice < len(etudiants):
                print(etudiants[indice])
            else:
                print("Indice invalide.")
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
