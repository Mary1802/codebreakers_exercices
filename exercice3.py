# Exercice 3

matiere_1={"math", "physique", "informatique"}
matiere_2={"biologie", "informatique", "chimie"}

matieres_communes = matiere_1 & matiere_2
print("les matières communes sont :", matieres_communes)

matieres = matiere_1 | matiere_2
print("toutes les matières sont :", matieres)

matiere1 = matiere_1 - matiere_2
print("les matières de la matière 1 sont :", matiere1)