def password_generator():
    import string
    import secrets

    caracteres = string.ascii_letters + string.digits + string.punctuation

    while True:

        try:
            longueur = int(input("Choisis la longueur (8, 12 ou 16) : "))

        except ValueError:
            print("Erreur : tu dois entrer un nombre !")
            continue

        if longueur == 8 or longueur == 12 or longueur == 16:

            majuscule = secrets.choice(string.ascii_uppercase)
            minuscule = secrets.choice(string.ascii_lowercase)
            chiffre = secrets.choice(string.digits)
            special = secrets.choice(string.punctuation)

            mot_de_passe = majuscule + minuscule + chiffre + special

            compteur = 4

            while compteur < longueur:
                mot_de_passe = mot_de_passe + secrets.choice(caracteres)
                compteur = compteur + 1

            liste_caracteres = list(mot_de_passe)
            secrets.SystemRandom().shuffle(liste_caracteres)
            mot_de_passe = "".join(liste_caracteres)

            print("Mot de passe :", mot_de_passe)

            continuer = input("Générer un autre mot de passe ? (o/n) : ")

            if continuer != "o":
                break

        else:
            print("Choix invalide !")