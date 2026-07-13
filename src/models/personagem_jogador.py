from src.models.personagem import Personagem

class PersonagemJogador(Personagem):
    """Representa um personagem controlado pelo jogador"""
    
    def __init__(self, nome, forca, inteligencia, saude, classe, raca):
        super().__init__(nome, forca, inteligencia, saude)
        self.classe_personagem = classe
        self.raca_personagem = raca
        self._aplicar_bonus_classe_raca()
    
    def _aplicar_bonus_classe_raca(self):
        """Aplica os bônus da classe e raça"""
        self.forca += self.classe_personagem.bonus_forca
        self.inteligencia += self.classe_personagem.bonus_inteligencia
        
        if self.raca_personagem.bonus_atributo == "forca":
            self.forca += self.raca_personagem.valor_bonus
        elif self.raca_personagem.bonus_atributo == "inteligencia":
            self.inteligencia += self.raca_personagem.valor_bonus
        elif self.raca_personagem.bonus_atributo == "saude":
            self.saude += self.raca_personagem.valor_bonus
        
        # Atualiza NH após os bônus
        self.nh_fisico = (self.forca + self.saude) // 2
        self.nh_mental = (self.inteligencia + self.saude) // 2
        self.pontos_de_vida = self.saude * 10
        self.pontos_de_vida_max = self.saude * 10
    
    def subir_de_nivel(self):
        """Sobe de nível com bônus específicos para jogador"""
        super().subir_de_nivel()
        self.forca += 1
        self.inteligencia += 1
        self.saude += 1
        self.nh_fisico = (self.forca + self.saude) // 2
        self.nh_mental = (self.inteligencia + self.saude) // 2