montant_initial = 5000
taux_rendement = 10
gain_annuel = montant_initial * (taux_rendement / 100)
print(f"le gain annuel est : {gain_annuel:.2f}€")


montant_initial +=  5000
taux_rendement += 2
new_gain = montant_initial * (taux_rendement / 100)
print(f"le new gain annuel est : {new_gain:.2f}€")


montant_final = montant_initial + new_gain
print(f"Le montant final après rendement est : {montant_final:.2f} €")

retrait = 10
montant_final -= montant_final * (retrait / 100)
print(f"Le montant après retrait est : {montant_final:.2f} €")

taux_rendement -= 1
nouveau_gain = montant_final * (taux_rendement / 100)
new_montant_final = montant_final + nouveau_gain
print(f"Le montant final après retrait est : {new_montant_final:.2f} €")
