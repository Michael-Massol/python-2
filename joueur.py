import random


class Joueur:
    
    def __init__(self, nom: str):
        self.nom = nom
        self.score = 0
    
    def incrementer_score(self):

        self.score += 1
    
    def obtenir_score(self) -> int:
        return self.score


class JoueurHumain(Joueur):
    
    def __init__(self):
        super().__init__("Humain")
    
    def faire_choix(self, gestionnaire_choix) -> str:
        while True:
            print("\n--- Votre tour ---")
            print("Choix disponibles: Pierre (p), Papier (pa), Ciseaux (c)")
            print("Tapez 'quitter' ou 'q' pour arrêter le jeu")
            
            entree = input("\nVotre choix: ").strip()
            
            # Vérifier si le joueur veut quitter
            if entree.lower() in ['quitter', 'q']:
                return 'quitter'
            
            # Normaliser et valider le choix
            choix = gestionnaire_choix.obtenir_choix_normalise(entree)
            
            if choix:
                return choix
            else:
                print("\n WARNING: Entrée invalide! Veuillez choisir parmi: pierre (p), papier (pa), ciseaux (c)")


class JoueurOrdinateur(Joueur):
    
    def __init__(self):
        super().__init__("Ordinateur")
    
    def faire_choix(self, gestionnaire_choix) -> str:
        choix_possibles = gestionnaire_choix.get_choix_possibles()
        return random.choice(choix_possibles)