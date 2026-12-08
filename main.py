from tools.password_generator import password_generator

while True:

    print("\n===== SECURITY TOOLKIT =====")
    print("1. Password Generator")
    print("2. Password Checker")
    print("3. IP Calculator")
    print("4. File Analyzer")
    print("5. Port Scanner")
    print("6. Log Analyzer")
    print("0. Quitter")

    choix = input("\nChoisis un outil : ")

    if choix == "1":
        password_generator()

    elif choix == "0":
        print("Fermeture du programme...")
        break

    else:
        print("Option sélectionnée :", choix)