import random

class Dado:
    """Representa um dado de 6 faces"""
    
    def __init__(self, faces=6):
        self.faces = faces
    
    def rolar(self):
        """Rola o dado e retorna um valor entre 1 e faces"""
        return random.randint(1, self.faces)