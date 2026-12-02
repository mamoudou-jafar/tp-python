# calcul de la moyenne d'un module
nom_module = "Programmation Python"
note_cc = 12.5
note_projet = 15
note_exament = 9.5

moyenne = note_cc * 0.2 +note_projet * 0.2 + note_exament * 0.6

print("Module :", nom_module)
print("Moyenne :", round(moyenne,2))

if moyenne >= 10:
    print("Module valide")  
else:
    print("Module non valide")