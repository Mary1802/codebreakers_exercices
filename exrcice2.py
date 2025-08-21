#Exercice 2
noms_etudiants = {
    "Alice":21,
    "Bob":22,
    "Charlie":20
}
noms_etudiants.update({"David": 23})
noms_etudiants["Alice"] = 22
del noms_etudiants["Charlie"]

for key, value in noms_etudiants.items():
    print(key,":" ,value)
    break