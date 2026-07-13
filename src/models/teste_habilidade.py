from src.models.dado import Dado

class TesteHabilidade:
    """Representa um teste de habilidade com 3 dados de 6 faces"""
    
    def __init__(self, tipo_teste, valor_nh):
        self.tipo_teste = tipo_teste  # "Fisico" ou "Mental"
        self.valor_nh = valor_nh
        self.resultado = 0
        self.sucesso = False
        self.dados = [Dado() for _ in range(3)]
    
    def executar_teste(self):
        """Executa o teste e retorna o resultado"""
        self.resultado = sum(dado.rolar() for dado in self.dados)
        self.sucesso = self.verificar_sucesso()
        return self.resultado
    
    def verificar_sucesso(self):
        """Verifica se o teste foi bem-sucedido (resultado < NH)"""
        return self.resultado < self.valor_nh