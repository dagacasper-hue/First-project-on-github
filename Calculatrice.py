a = input("Entrez le premier nombre : ")
a = float(a)
b = input("Entrez le second nombre :  ")#On peut aussi faire b= float(input("Entrez le second nombre :  "))
b = float(b)

operation = input("Quelle opération ? (+,-,* ou /) : ")
if operation == "+" or operation == "-" or operation == "*" or operation == "/" :
    print("Choix valide")
    if  operation == "/" and b == 0 : 
        print("Erreur!!! Division par 0 invalide")
if operation == "+" : 
      somme = a + b
      print("La somme est: ", somme)
elif operation == "-" : 
     soustraction = a - b
     print("La soustraction donne: ", soustraction)
elif operation == "*" : 
     multiplication = a * b
     print("La multiplication donne: ", multiplication)
elif  operation == "/" : 
     division = a / b
     print("La division donne: ", division)
else : 
     print("Choix invalide")
