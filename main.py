
nom = "mathis"
age = "23"
n = input("dans combien d'annees ? ") 

try:
    age_n = int(age) + int(n)
except:print("ERREUR : mettre une valeure num")

age_prochain = int(age) + 1


print("vous vous appelez "+ nom + ", vous avez " + str(age) + " ans")
print("l'an prochain vous aurez " + str(age_prochain) + " ans")

print("Dans " + n + " ans, vous aurez " + str(age_n) + " ans")

#str -> int donc on passe le 23 en valeur num
#comme age est un chiffre il faut le convertir avec fonction string (str)