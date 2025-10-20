nom = "Soupe"
prix_unitaire = 3.00
quantite_en_stock = 3

print(f"Nom du produit : {nom}")
print(f"Prix unitaire : {prix_unitaire:.2f} €")
print(f"Quantite en stock : {quantite_en_stock}")
print(f"Valeur du produit : {prix_unitaire * quantite_en_stock:.2f} €") 

prix_unitaire *= 1.10
print(f"\nLe prix après inflation est de : {prix_unitaire:.2f} €")

quantite_achat = int(input("\nCombien de produits souhaitez-vous acheter ? "))

if quantite_achat <= quantite_en_stock:
   quantite_achat -= quantite_en_stock
   print(f"Vous avez acheté {quantite_achat} {nom}(s).")
   print(f"Stock restant : {quantite_en_stock}")

else:
    print("Stock insuffisant !")


nom = "Soupe"
prix_unitaire = 3.3
quantite_en_stock = 3

print(f"Nom du produit (apres mise à jour): {nom}")
print(f"Prix unitaire : {prix_unitaire:.2f} €")
print(f"Quantite en stock : {quantite_en_stock}")

