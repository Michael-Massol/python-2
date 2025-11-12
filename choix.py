from typing import List, Tuple, Dict


class Choix:
    
    def __init__(self):
        # Dictionnaire des choix avec leurs règles de victoire
        self.regles: Dict[str, List[str]] = {
            'pierre': ['ciseaux'],
            'papier': ['pierre'],
            'ciseaux': ['papier']
        }
        
        # Liste de tuples pour les choix valides et leurs alias
        self.choix_valides: List[Tuple[str, str]] = [
            ('pierre', 'p'),
            ('papier', 'pa'),
            ('ciseaux', 'c')
        ]
    
    def obtenir_choix_normalise(self, entree: str) -> str:
        """Normalise l'entrée utilisateur"""
        entree_lower = entree.lower().strip()
        
        for choix, alias in self.choix_valides:
            if entree_lower == choix or entree_lower == alias:
                return choix
        return ""
    
    def get_choix_possibles(self) -> List[str]:
        return list(self.regles.keys())
    
    def determiner_gagnant(self, choix1: str, choix2: str) -> int:
        if choix1 == choix2:
            return 0
        if choix2 in self.regles[choix1]:
            return 1
        return -1