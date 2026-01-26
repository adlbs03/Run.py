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
    sessions_stats, kms_stats, type_session_stats = user_stats()
    analyze_stats(sessions_stats, kms_stats, type_session_stats)

def user_stats():
    print("Lets see and analyze your statistic of the week ! ")
    session_stats = (input("How many session have you done ? "))
    kms_stats = (input("How many kilometers have you done ? "))
    type_session_stats = (input("Tell us more about the type of session you've done. Like EasyRun, Tempo, Seuil, LongRun, VMA, etc : "))
    return session_stats, kms_stats, type_session_stats

def analyze_stats(session_stats, kms_stats, type_session_stats):
    if session_stats < 1:
            print("So you don't run this week")
    if kms_stats <= 10:
        print("You did a chill week, remember that volume is a key to progress")
    if kms_stats >= 15 and kms_stats <= 19:
        print("You did an easygoing week, remember that volume is a key to progress")
    if kms_stats >= 20 and kms_stats <= 24:
        print("You did a good/okay volume this week, progression is maybe little bit slow but you have a better protection against injuries")
    if kms_stats >= 25 and kms_stats <= 29:
        print("You did a strong week with an interessant volume, be sure to include 1 specific run in this type of week to protect from injuries")
    if kms_stats >= 30 and kms_stats <= 39:
        print("You did a very good week, this volume is perfect for progression in your case")
    if kms_stats >= 40:
        print("You did an heavy week, may sure to take rest, and do some exercices to prevent from injuries. ")
    if "VMA" in type_session_stats or "Seuil" in type_session_stats:
            print("Good, you put some fast training to build your strenght, that's an important key. Never foreget to not push more than the program does")
    if "Longrun" in type_session_stats or "Easyrun" in type_session_stats:
            print("The longruns are important, specially to train for long distance, and easyrun are the base of every plan to accumulate volume without risk.")
    for type_session_stats in type_session_stats.split(","):
        if "VMA" in type_session_stats:
            input("How many VMA session have you done this week ? ")
            return print("VMA session are important to build your speed and strenght, but be sure to not do more than 1 session every 7 days to avoid injuries.")
        if "Seuil" in type_session_stats:
            input("How many Seuil session have you done this week ? ")
            return print("Seuil session are important to build your endurance at a fast pace, but be sure to not do more than 1 session every 7 days to avoid injuries.")
        if "Longrun" in type_session_stats:
            input("How many Longrun session have you done this week ? ")
            return print("Longrun are important to build your endurance for long distance, be sure to do them at a comfortable pace.")
        if "Easyrun" in type_session_stats:
            input("How many Easyrun session have you done this week ? ")
            return print("Easyrun are the base of every training plan, they help to accumulate volume without risk of injury.")
    return



if __name__ == "__main__":
    main()