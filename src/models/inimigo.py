from src.models.personagem import Personagem
import random

class Inimigo(Personagem):
    """Representa um inimigo no jogo"""
    
    def __init__(self, nome, forca, inteligencia, saude, tipo_inimigo, recompensa_xp):
        super().__init__(nome, forca, inteligencia, saude)
        self.tipo_inimigo = tipo_inimigo
        self.recompensa_experiencia = recompensa_xp
        self.comportamento = "agressivo"
    
    def decidir_acao(self):
        """Decide a ação do inimigo baseado no comportamento"""
        if self.comportamento == "agressivo":
            return "atacar"
        elif self.comportamento == "defensivo":
            return "defender" if random.random() < 0.3 else "atacar"
        else:
            return "fugir" if self.pontos_de_vida < self.pontos_de_vida_max * 0.3 else "atacar"
    
    def dropar_item(self):
        """Retorna um item aleatório que o inimigo pode dropar"""
        return None