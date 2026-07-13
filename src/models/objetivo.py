class Objetivo:
    """Representa um objetivo dentro de uma missão"""
    
    def __init__(self, descricao):
        self.descricao = descricao
        self.concluido = False
    
    def marcar_concluido(self):
        """Marca o objetivo como concluído"""
        self.concluido = True