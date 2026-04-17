from maths.operations import addition, soustraction, multiplication
from maths.statistiques import moyenne, maximum, minimum
from utils.string_utils import inverser_chaine, compter_mots

# 1. Opérations mathématiques
print("Opérations mathématiques ")
print("Addition      :", addition(10, 5))
print("Soustraction  :", soustraction(10, 5))
print("Multiplication:", multiplication(10, 5))

# 2. Statistiques
liste = [10, 20, 30, 40, 50]
print("\nStatistiques ")
print("Moyenne :", moyenne(liste))
print("Maximum :", maximum(liste))
print("Minimum :", minimum(liste))

# 3. Chaînes de caractères
chaine = "Bonjour tout le monde"
print("\n=== Chaînes de caractères ===")
print("Inversée    :", inverser_chaine(chaine))
print("Nombre mots :", compter_mots(chaine))