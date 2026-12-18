class Materiau:
    def __init__(self, nom, conductivite):
        self.nom = nom
        self.conductivite = conductivite

class Mur:
    def __init__(self, materiau, epaisseur, surface, T1, T2):
        self.materiau = materiau
        self.epaisseur = epaisseur
        self.surface = surface
        self.T1 = T1
        self.T2 = T2
        
    def calculer_resistance(self):
        return self.epaisseur / (self.materiau.conductivite * self.surface)

class SimulateurThermique:
    def __init__(self, mur):
        self.mur = mur
    def calculer_puissance(self):
        R = self.mur.calculer_resistance()
        return abs(self.mur.T1 - self.mur.T2) / R
    def calculer_flux(self):
        return self.calculer_puissance() / self.mur.surface

    def afficher_resultats(self):
        print("\n========== RESULTATS ==========")
        print("Materiau :", self.mur.materiau.nom)
        print("Resistance thermique :",
          round(self.mur.calculer_resistance(), 4), "K/W")
        print("Puissance thermique :",
          round(self.calculer_puissance(), 2), "W")
        print("Flux thermique :",
          round(self.calculer_flux(), 2), "W/m2")
        print("================================")

print("SIMULATEUR DE CONDUCTION THERMIQUE")
nom = input("Entrez le nom du materiau : ")
conductivite = float(input("Conductivite thermique (W/m.K) : "))
epaisseur = float(input("Epaisseur du mur (m) : "))
surface = float(input("Surface du mur (m2) : "))
T1 = float(input("Temperature chaude (C) : "))
T2 = float(input("Temperature froide (C) : "))

materiau = Materiau(nom, conductivite)
mur = Mur(materiau, epaisseur, surface, T1, T2)
simulateur = SimulateurThermique(mur)
simulateur.afficher_resultats()
