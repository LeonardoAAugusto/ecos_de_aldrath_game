class RacaPersonagem:
    """Representa a raça de um personagem jogador"""
    
    def __init__(self, nome, bonus_atributo, valor_bonus):
        self.nome = nome
        self.bonus_atributo = bonus_atributo  # "forca", "inteligencia", "saude"
        self.valor_bonus = valor_bonus
    
    @classmethod
    def criar_racas_padrao(cls):
        """Cria as raças padrão do jogo"""
        return [
            cls("Humano", "forca", 1),
            cls("Elfo", "inteligencia", 2),
            cls("Anão", "saude", 2)
        ]