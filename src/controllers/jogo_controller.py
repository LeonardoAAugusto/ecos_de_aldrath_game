import pickle
import os
from src.models.jogador import Jogador
from src.models.inimigo import Inimigo
from src.models.missao import Missao
from src.models.objetivo import Objetivo
from src.models.classe_personagem import ClassePersonagem
from src.models.raca_personagem import RacaPersonagem

class JogoController:
    """Controlador principal do jogo"""
    
    def __init__(self):
        self.nome = "Ecos de Aldrath"
        self.jogadores = []
        self.missoes = []
        self.inimigos = []
        self.turno_atual = 0
        self.estado = "inicial"
        self.personagem_principal = None
        self._inicializar_dados()
    
    def _inicializar_dados(self):
        """Inicializa os dados padrão do jogo"""
        # Criar missões
        missao1 = Missao("O Chamado de Aldrath", "Investigue as fendas que estão surgindo", 50)
        missao1.adicionar_objetivo(Objetivo("Falar com o ancião da vila"))
        missao1.adicionar_objetivo(Objetivo("Investigar a primeira fenda"))
        self.missoes.append(missao1)
        
        missao2 = Missao("A Relíquia Perdida", "Recupere a relíquia sagrada", 100)
        missao2.adicionar_objetivo(Objetivo("Entrar na masmorra"))
        missao2.adicionar_objetivo(Objetivo("Derrotar o Guardião Corrompido"))
        missao2.adicionar_objetivo(Objetivo("Pegar a relíquia"))
        self.missoes.append(missao2)
        
        # Criar inimigos
        self.inimigos = [
            Inimigo("Lobo Sombrio", 8, 3, 6, "comum", 30),
            Inimigo("Espectro do Véu", 4, 12, 5, "magico", 45),
            Inimigo("Guardião Corrompido", 15, 8, 12, "chefe", 100)
        ]
    
    def iniciar_jogo(self):
        """Inicia o jogo"""
        self.estado = "jogando"
        self.turno_atual = 0
    
    def adicionar_jogador(self, jogador):
        """Adiciona um jogador ao jogo"""
        if jogador not in self.jogadores:
            self.jogadores.append(jogador)
    
    def proximo_turno(self):
        """Avança para o próximo turno"""
        self.turno_atual += 1
        self.verificar_vitoria()
        self.verificar_derrota()
    
    def verificar_vitoria(self):
        """Verifica se o jogador venceu o jogo"""
        if all(missao.concluida for missao in self.missoes):
            self.estado = "vitoria"
            return True
        return False
    
    def verificar_derrota(self):
        """Verifica se o jogador perdeu o jogo"""
        if self.personagem_principal and not self.personagem_principal.esta_vivo():
            self.estado = "derrota"
            return True
        return False
    
    def finalizar_jogo(self):
        """Finaliza o jogo"""
        self.estado = "finalizado"
    
    def criar_personagem(self, nome, forca, inteligencia, saude, classe_nome, raca_nome):
        """Cria um novo personagem para o jogador principal"""
        classes = {c.nome: c for c in ClassePersonagem.criar_classes_padrao()}
        racas = {r.nome: r for r in RacaPersonagem.criar_racas_padrao()}
        
        classe = classes.get(classe_nome)
        raca = racas.get(raca_nome)
        
        if not classe or not raca:
            raise ValueError("Classe ou raça inválida")
        
        jogador = Jogador("Jogador1")
        personagem = jogador.criar_personagem(nome, forca, inteligencia, saude, classe, raca)
        
        self.adicionar_jogador(jogador)
        self.personagem_principal = personagem
        
        return personagem
    
    def salvar_jogo(self, arquivo="save.pkl"):
        """Salva o estado do jogo em um arquivo"""
        os.makedirs("data/saves", exist_ok=True)
        with open(f"data/saves/{arquivo}", "wb") as f:
            pickle.dump(self, f)
    
    @staticmethod
    def carregar_jogo(arquivo="save.pkl"):
        """Carrega o estado do jogo de um arquivo"""
        try:
            with open(f"data/saves/{arquivo}", "rb") as f:
                return pickle.load(f)
        except FileNotFoundError:
            return None
    
    def get_classes_disponiveis(self):
        """Retorna as classes disponíveis"""
        return ClassePersonagem.criar_classes_padrao()
    
    def get_racas_disponiveis(self):
        """Retorna as raças disponíveis"""
        return RacaPersonagem.criar_racas_padrao()