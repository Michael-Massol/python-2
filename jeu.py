from choix import Choix
from joueur import JoueurHumain, JoueurOrdinateur
from statistiques import Statistiques


class JeuPierrePapierCiseaux:
    
    def __init__(self):
        self.gestionnaire_choix = Choix()
        self.humain = JoueurHumain()
        self.ordinateur = JoueurOrdinateur()
        self.stats = Statistiques()
        self.tour_actuel = 0
    
    def afficher_entete(self):
        print("\n" + "="*50)
        print("🎮 PIERRE - PAPIER - CISEAUX 🎮")
        print("="*50)
        print("Bienvenue! Affrontez l'ordinateur!")
        print("="*50)
    
    def afficher_resultat_manche(self, choix_humain: str, choix_ordi: str, resultat: int):
        print("\n" + "-"*50)
        print(f"Vous avez choisi: {choix_humain.upper()}")
        print(f"L'ordinateur a choisi: {choix_ordi.upper()}")
        print("-"*50)
        
        resultat_texte = ""
        if resultat == 1:
            print("🎉 Vous avez GAGNÉ cette manche!")
            resultat_texte = "Victoire"
        elif resultat == -1:
            print("😞 Vous avez PERDU cette manche!")
            resultat_texte = "Défaite"
        else:
            print("🤝 ÉGALITÉ!")
            resultat_texte = "Égalité"
        
        return resultat_texte
    
    def afficher_scores(self):
        print(f"\n📊 Score: Vous {self.humain.obtenir_score()} - {self.ordinateur.obtenir_score()} Ordinateur")
    
    def jouer_manche(self) -> bool:
        self.tour_actuel += 1
        print(f"\n{'='*50}")
        print(f"MANCHE #{self.tour_actuel}")
        print(f"{'='*50}")
        
        choix_humain = self.humain.faire_choix(self.gestionnaire_choix)
        
        if choix_humain == 'quitter':
            return False
        
        choix_ordi = self.ordinateur.faire_choix(self.gestionnaire_choix)

        resultat = self.gestionnaire_choix.determiner_gagnant(choix_humain, choix_ordi)
        
        resultat_texte = self.afficher_resultat_manche(choix_humain, choix_ordi, resultat)
        
        if resultat == 1:
            self.humain.incrementer_score()
        elif resultat == -1:
            self.ordinateur.incrementer_score()
        
        self.stats.ajouter_manche(self.tour_actuel, choix_humain, choix_ordi, resultat_texte)

        self.afficher_scores()
        
        return True
    
    def lancer(self):
        self.afficher_entete()
        
        continuer = True
        while continuer:
            continuer = self.jouer_manche()
        
        print("\n" + "="*50)
        print("🏁 FIN DU JEU")
        print("="*50)
        print("Merci d'avoir joué!")
        
        self.stats.afficher_statistiques(self.humain, self.ordinateur)