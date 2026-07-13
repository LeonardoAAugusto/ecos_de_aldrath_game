class ClassePersonagem:
    """Representa a classe de um personagem jogador"""
    
    def __init__(self, nome, bonus_forca, bonus_inteligencia):
        self.nome = nome
        self.bonus_forca = bonus_forca
        self.bonus_inteligencia = bonus_inteligencia
    
    @classmethod
    def criar_classes_padrao(cls):
        """Cria as classes padrão do jogo"""
        return [
            cls("Guerreiro", 3, 0),
            cls("Mago", 0, 3),
            cls("Ladino", 1, 1)
        ]