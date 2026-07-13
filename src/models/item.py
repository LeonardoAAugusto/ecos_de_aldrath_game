from abc import ABC, abstractmethod

class Item(ABC):
    """Classe abstrata base para todos os itens"""
    
    def __init__(self, nome, descricao, valor):
        self.nome = nome
        self.descricao = descricao
        self.valor = valor
    
    @abstractmethod
    def usar(self, personagem):
        """Usa o item em um personagem"""
        pass

class Arma(Item):
    """Representa uma arma"""
    
    def __init__(self, nome, descricao, valor, dano, tipo_arma):
        super().__init__(nome, descricao, valor)
        self.dano = dano
        self.tipo_arma = tipo_arma
    
    def usar(self, personagem):
        """Usar arma (atacar)"""
        pass
    
    def atacar_com(self, alvo):
        """Ataca um alvo com esta arma"""
        dano_total = self.dano + alvo.forca // 2
        alvo.receber_dano(dano_total)
        return dano_total

class Armadura(Item):
    """Representa uma armadura"""
    
    def __init__(self, nome, descricao, valor, defesa):
        super().__init__(nome, descricao, valor)
        self.defesa = defesa
    
    def usar(self, personagem):
        """Equipa a armadura no personagem"""
        pass
    
    def equipar(self):
        """Equipa a armadura"""
        pass

class Consumivel(Item):
    """Representa um item consumível"""
    
    def __init__(self, nome, descricao, valor, quantidade_cura):
        super().__init__(nome, descricao, valor)
        self.quantidade_cura = quantidade_cura
    
    def usar(self, personagem):
        """Consome o item e cura o personagem"""
        personagem.recuperar_saude(self.quantidade_cura)
    
    def consumir(self, personagem):
        """Método alternativo para consumir"""
        self.usar(personagem)