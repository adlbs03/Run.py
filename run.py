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
    kms_stats, type_session_list = user_stats()
    analyze_kms(kms_stats)
    analyze_type_session(type_session_list)

def user_stats():
    print("Lets see and analyze your statistic of the week ! ")
    session_stats = int(input("How many session have you done ? "))
    
    if int(session_stats) < 1:
            print("So you don't run this week")
            return
    
    kms_stats = int(input("How many kilometers have you done ? "))

    type_session_list = input("Tell us more about the type of session you've done. Like EasyRun, Tempo, Seuil, LongRun, VMA, etc : ").strip().split(",")
    type_session_list = [s.strip().lower() for s in type_session_list if s.strip()]
    return kms_stats, type_session_list

def analyze_kms(kms_stats):
    if kms_stats <= 10:
        print("You did a chill week, remember that volume is a key to progress")
    elif kms_stats >= 15 and kms_stats <= 19:
        print("You did an easygoing week, remember that volume is a key to progress")
    elif kms_stats >= 20 and kms_stats <= 24:
        print("You did a good/okay volume this week, progression is maybe little bit slow but you have a better protection against injuries")
    elif kms_stats >= 25 and kms_stats <= 29:
        print("You did a strong week with an interessant volume, be sure to include 1 specific run in this type of week to protect from injuries")
    elif kms_stats >= 30 and kms_stats <= 39:
        print("You did a very good week, this volume is perfect for progression in your case")
    elif kms_stats >= 40:
        print("You did an heavy week, may sure to take rest, and do some exercices to prevent from injuries. ")
    return

def analyze_type_session(type_session_list):
    for session in type_session_list:
        if session == "vma":
            input("How many VMA session have you done this week ? ")
            print("VMA session are important to build your speed and strenght, but be sure to not do more than 1 session every 7 days to avoid injuries.")
        if session == "seuil":
            input("How many Seuil session have you done this week ? ")
            print("Seuil session are important to build your endurance at a fast pace, but be sure to not do more than 1 session every 7 days to avoid injuries.")
        if session == "longrun":
            input("How many Longrun session have you done this week ? ")
            print("Longrun are important to build your endurance for long distance, be sure to do them at a comfortable pace.")
        if session == "easyrun":
            input("How many Easyrun session have you done this week ? ")
            print("Easyrun are the base of every training plan, they help to accumulate volume without risk of injury.")
    return

if __name__ == "__main__":
    main()