from src.models.objetivo import Objetivo

class Missao:
    """Representa uma missão no jogo"""
    
    def __init__(self, titulo, descricao, recompensa_xp):
        self.titulo = titulo
        self.descricao = descricao
        self.concluida = False
        self.recompensa_xp = recompensa_xp
        self.objetivos = []
    
    def adicionar_objetivo(self, objetivo):
        """Adiciona um objetivo à missão"""
        if isinstance(objetivo, Objetivo):
            self.objetivos.append(objetivo)
    
    def verificar_conclusao(self):
        """Verifica se todos os objetivos foram concluídos"""
        if not self.objetivos:
            return False
        self.concluida = all(obj.concluido for obj in self.objetivos)
        return self.concluida
    
    def entregar_recompensa(self, personagem):
        """Entrega a recompensa da missão ao personagem"""
        if self.concluida:
            personagem.ganhar_experiencia(self.recompensa_xp)
            return True
        return False