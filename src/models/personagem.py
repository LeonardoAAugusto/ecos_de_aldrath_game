from abc import ABC, abstractmethod
from src.models.inventario import Inventario
from src.models.teste_habilidade import TesteHabilidade

class Personagem(ABC):
    """Classe abstrata base para todos os personagens"""
    
    def __init__(self, nome, forca, inteligencia, saude):
        # Validação dos atributos (devem estar entre 3 e 18)
        self._validar_atributo(forca, "Força")
        self._validar_atributo(inteligencia, "Inteligência")
        self._validar_atributo(saude, "Saúde")
        
        self.nome = nome
        self.forca = forca
        self.inteligencia = inteligencia
        self.saude = saude
        self.nh_fisico = (forca + saude) // 2
        self.nh_mental = (inteligencia + saude) // 2
        self.pontos_de_vida = saude * 10
        self.pontos_de_vida_max = saude * 10
        self.nivel = 1
        self.experiencia = 0
        self.experiencia_proximo_nivel = 100
        self.inventario = Inventario()
    
    def _validar_atributo(self, valor, nome_atributo):
        """Valida se o atributo está entre 3 e 18"""
        if not 3 <= valor <= 18:
            raise ValueError(f"{nome_atributo} deve estar entre 3 e 18")
    
    def atacar(self, alvo):
        """Realiza um ataque contra outro personagem"""
        dano = self.forca + self.nivel
        alvo.receber_dano(dano)
        return dano
    
    def defender(self):
        """Prepara defesa (a ser implementado nas subclasses)"""
        pass
    
    def usar_item(self, item):
        """Usa um item do inventário"""
        item.usar(self)
        self.inventario.remover_item(item)
    
    def realizar_teste_fisico(self):
        """Realiza um teste físico"""
        teste = TesteHabilidade("Fisico", self.nh_fisico)
        resultado = teste.executar_teste()
        return teste.sucesso, resultado
    
    def realizar_teste_mental(self):
        """Realiza um teste mental"""
        teste = TesteHabilidade("Mental", self.nh_mental)
        resultado = teste.executar_teste()
        return teste.sucesso, resultado
    
    def receber_dano(self, valor):
        """Recebe dano e reduz os pontos de vida"""
        self.pontos_de_vida = max(0, self.pontos_de_vida - valor)
    
    def recuperar_saude(self, valor):
        """Recupera pontos de vida"""
        self.pontos_de_vida = min(self.pontos_de_vida_max, self.pontos_de_vida + valor)
    
    def esta_vivo(self):
        """Verifica se o personagem está vivo"""
        return self.pontos_de_vida > 0
    
    def ganhar_experiencia(self, valor):
        """Ganha experiência e verifica se sobe de nível"""
        self.experiencia += valor
        while self.experiencia >= self.experiencia_proximo_nivel:
            self.subir_de_nivel()
    
    def subir_de_nivel(self):
        """Sobe de nível (a ser implementado nas subclasses)"""
        self.nivel += 1
        self.experiencia -= self.experiencia_proximo_nivel
        self.experiencia_proximo_nivel = int(self.experiencia_proximo_nivel * 1.5)
        self.pontos_de_vida_max += 10
        self.pontos_de_vida = self.pontos_de_vida_max