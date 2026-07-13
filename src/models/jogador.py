class Jogador:
    """Representa um jogador humano"""
    
    def __init__(self, nome):
        self.nome = nome
        self.personagem = None
    
    def criar_personagem(self, nome, forca, inteligencia, saude, classe, raca):
        """Cria um personagem para o jogador"""
        from src.models.personagem_jogador import PersonagemJogador
        self.personagem = PersonagemJogador(nome, forca, inteligencia, saude, classe, raca)
        return self.personagem
    
    def escolher_acao(self):
        """Interface para escolher ação (será implementada na UI)"""
        pass
    
    def controlar(self, personagem):
        """Associa um personagem ao jogador"""
        self.personagem = personagem