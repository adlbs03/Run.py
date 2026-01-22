#Basé sur Strava
#compter le nombre de kms et seances effectuer dans une semaine en course a pied
#compter le nombre de kms et seances au mois, puis à l'année
#* compter le nombre de séances VMA/Seuil
#* compter le nombre de séances Sortie Longue
#* compter le nombre de séances easyrun
#produire un graphique de ces données
#demander quels sont les objectifs à venir
#calculer une moyenne de tout ça, et en déduire des conclusions et conseils personalisés via une API IA

def main():
    stats = user_stat()
    analyze_stats(stats)
    # Ici, vous pouvez ajouter des appels aux fonctions que vous allez créer
    # pour gérer les différentes fonctionnalités décrites dans le plan.

def user_stat():
    try:
        return input("Statistiques de course à pied cette semaine : (nombre de séances, kms parcourus, types de séances(VMA/Seuil, Sortie Longue, easyrun))\n")
    except ValueError:
        print("Entrée invalide. Veuillez réessayer.")

def analyze_stats(stats):
    # Analyser les statistiques et fournir des conseils personnalisés
    if "VMA" in stats or "seuil" in stats:
        print("Vous avez inclus des séances de VMA et ou seuil cette semaine. Continuez ainsi pour améliorer votre vitesse !")
    if "Sortie Longue" in stats:
        print("Les sorties longues sont excellentes pour l'endurance. Assurez-vous de bien vous hydrater !")
    if "easyrun" in stats:
        print("Les easyruns sont parfaits pour la récupération. N'oubliez pas de les intégrer régulièrement dans votre programme.")
    elif not stats:
        print("Aucune donnée fournie. Veuillez entrer vos statistiques de course à pied.")
    elif not any(keyword in stats for keyword in ["VMA", "seuil", "Sortie Longue", "easyrun"]):
        print("Aucune séance spécifique détectée. Essayez d'inclure des séances de VMA, seuil, sortie longue ou easyrun pour un entraînement équilibré.")
    return

if __name__ == "__main__":
    main()