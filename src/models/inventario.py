class Inventario:
    """Representa o inventário de um personagem"""
    
    def __init__(self, capacidade_maxima=20):
        self.capacidade_maxima = capacidade_maxima
        self.itens = []
    
    def adicionar_item(self, item):
        """Adiciona um item ao inventário"""
        if len(self.itens) < self.capacidade_maxima:
            self.itens.append(item)
            return True
        return False
    
    def remover_item(self, item):
        """Remove um item do inventário"""
        if item in self.itens:
            self.itens.remove(item)
            return True
        return False
    
    def listar_itens(self):
        """Retorna a lista de itens"""
        return self.itens.copy()