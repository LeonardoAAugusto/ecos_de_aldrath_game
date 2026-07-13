import pygame
import sys
import os
import random

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.controllers.jogo_controller import JogoController
from src.models.combate import Combate
from src.models.missao import Missao
from src.models.objetivo import Objetivo
from src.models.item import Consumivel, Arma, Armadura

# ===== CONFIGURAÇÕES =====
LARGURA = 1000
ALTURA = 700

# ===== CORES =====
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
AZUL = (50, 150, 255)
VERDE = (50, 200, 50)
VERMELHO = (200, 50, 50)
AMARELO = (255, 255, 0)
CINZA = (150, 150, 150)
CINZA_CLARO = (200, 200, 200)
DOURADO = (255, 215, 0)
ROXO = (138, 43, 226)
LARANJA = (255, 165, 0)
MARROM = (139, 69, 19)
AZUL_ESCURO = (25, 25, 112)

class JogoVisual:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption("⚔️ Ecos de Aldrath - RPG Completo")
        self.clock = pygame.time.Clock()
        self.fonte = pygame.font.Font(None, 24)
        self.fonte_grande = pygame.font.Font(None, 48)
        self.fonte_pequena = pygame.font.Font(None, 16)
        self.fonte_media = pygame.font.Font(None, 20)
        
        self.jogo = JogoController()
        self.personagem_criado = False
        self.estado = "menu"
        
        # ===== DADOS DE CRIAÇÃO =====
        self.inputs = {"nome": "", "forca": "10", "inteligencia": "10", "saude": "14", 
                       "classe": "Guerreiro", "raca": "Humano"}
        self.input_ativo = None
        self.mensagem = ""
        self.tempo_mensagem = 0
        
        # ===== JOGADOR =====
        self.jogador_x = LARGURA // 2
        self.jogador_y = ALTURA // 2
        self.jogador_velocidade = 4
        self.jogador_direcao = "baixo"
        self.jogador_atacando = False
        self.jogador_tempo_ataque = 0
        
        # ===== INIMIGOS =====
        self.inimigos_visuais = []
        
        # ===== RELÍQUIAS (4 sagradas) =====
        self.reliquias = []
        self.reliquias_coletadas = 0
        self.criar_reliquias()
        
        # ===== NPCS =====
        self.npcs = []
        self.criar_npcs()
        
        # ===== SISTEMA DE DIÁLOGO =====
        self.dialogo_ativo = False
        self.dialogo_npc = None
        self.dialogo_linhas = []
        self.dialogo_indice = 0
        self.dialogo_tempo = 0
        self.dialogo_loja = False  # True se for uma loja
        self.dialogo_comprando = False
        
        # ===== ITENS DA LOJA =====
        self.itens_loja = []
        self.criar_loja()
        
        # ===== ITENS NO CHÃO =====
        self.itens_chao = []
        
        # ===== COMBATE =====
        self.combate_ativo = None
        self.texto_combate = ""
        self.tempo_texto_combate = 0
        self.mostrar_menu_combate = False
        
        # ===== INTERFACE =====
        self.mostrar_inventario = False
        self.mostrar_missoes = False
        self.animacao_menu = 0
        
        # ===== INICIALIZA =====
        self.posicionar_inimigos()
    
    def criar_loja(self):
        """Cria os itens disponíveis na loja"""
        self.itens_loja = [
            Consumivel("Poção de Cura", "Recupera 30 HP", 50, 30),
            Consumivel("Poção Grande", "Recupera 80 HP", 120, 80),
            Consumivel("Poção de Força", "Aumenta Força temporariamente", 100, 0),
            Arma("Espada Longa", "Espada de dois gumes", 200, 15, "corta"),
            Armadura("Armadura de Couro", "Armadura leve", 150, 5)
        ]
    
    def criar_reliquias(self):
        """Cria as 4 relíquias sagradas no mapa"""
        posicoes = [
            (150, 150),
            (LARGURA - 150, 150),
            (150, ALTURA - 150),
            (LARGURA - 150, ALTURA - 150)
        ]
        
        nomes = ["Relíquia do Fogo", "Relíquia da Água", "Relíquia da Terra", "Relíquia do Ar"]
        cores = [VERMELHO, AZUL, VERDE, DOURADO]
        
        for i, (x, y) in enumerate(posicoes):
            self.reliquias.append({
                'x': x,
                'y': y,
                'nome': nomes[i],
                'coletada': False,
                'raio': 15,
                'cor': cores[i],
                'brilho': 0
            })
    
    def criar_npcs(self):
        """Cria NPCs no mapa com diálogos da história"""
        self.npcs = [
            {
                'x': 300,
                'y': 200,
                'nome': "🧙 Ancião Aldrath",
                'cor': (100, 200, 100),
                'raio': 20,
                'tipo': "anciao",
                'dialogos': [
                    "Bem-vindo, aventureiro! Eu sou o Ancião Aldrath, guardião deste reino.",
                    "Há cem anos, os Guardiões selaram o Véu usando quatro relíquias sagradas.",
                    "Mas com o tempo, as relíquias foram perdidas em masmorras perigosas.",
                    "Agora, o Véu está se abrindo novamente. Criaturas sombrias invadem nossas terras!",
                    "Você deve recuperar as 4 Relíquias Sagradas e levá-las ao Santuário Central.",
                    "Apenas assim o Véu será selado para sempre e Aldrath estará salvo!",
                    "Encontre as relíquias: Fogo, Água, Terra e Ar. Boa sorte, herói!"
                ],
                'missao_dada': False
            },
            {
                'x': LARGURA - 300,
                'y': 200,
                'nome': "🛒 Comerciante",
                'cor': LARANJA,
                'raio': 20,
                'tipo': "comerciante",
                'dialogos': [
                    "Olá, aventureiro! Eu sou o comerciante local.",
                    "Tenho os melhores itens da região para ajudar em sua jornada.",
                    "Poções, armas, armaduras... Tudo que um herói precisa!",
                    "Use as setas para navegar e aperte ESPAÇO para comprar.",
                    "Volte sempre!"
                ],
                'missao_dada': False
            }
        ]
    
    def posicionar_inimigos(self):
        """Posiciona os inimigos no mapa"""
        self.inimigos_visuais = []
        for inimigo in self.jogo.inimigos:
            x = random.randint(100, LARGURA - 100)
            y = random.randint(100, ALTURA - 100)
            
            if "Lobo" in inimigo.nome:
                cor = (150, 80, 50)
            elif "Espectro" in inimigo.nome:
                cor = ROXO
            else:
                cor = VERMELHO
            
            self.inimigos_visuais.append({
                'x': x,
                'y': y,
                'inimigo': inimigo,
                'cor': cor,
                'direcao_x': random.choice([-1, 1]),
                'direcao_y': random.choice([-1, 1]),
                'tempo_mudanca': 0,
                'tomando_dano': 0,
                'tempo_ataque': 0
            })
    
    def executar(self):
        while True:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(60)
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                self.handle_keydown(event)
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                self.handle_click(pygame.mouse.get_pos())
    
    def handle_keydown(self, event):
        if self.estado == "menu":
            if event.key == pygame.K_RETURN:
                self.estado = "criacao"
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
        
        elif self.estado == "criacao":
            if event.key == pygame.K_RETURN and self.input_ativo is None:
                self.criar_personagem()
            elif event.key == pygame.K_ESCAPE:
                self.estado = "menu"
            else:
                if self.input_ativo:
                    if event.key == pygame.K_BACKSPACE:
                        self.inputs[self.input_ativo] = self.inputs[self.input_ativo][:-1]
                    elif event.key == pygame.K_TAB:
                        campos = ["nome", "forca", "inteligencia", "saude", "classe", "raca"]
                        if self.input_ativo in campos:
                            idx = campos.index(self.input_ativo)
                            self.input_ativo = campos[(idx + 1) % len(campos)]
                    else:
                        char = event.unicode
                        if char.isprintable():
                            if self.input_ativo == "nome" and len(self.inputs["nome"]) < 20:
                                self.inputs["nome"] += char
                            elif self.input_ativo in ["forca", "inteligencia", "saude"] and char.isdigit():
                                if len(self.inputs[self.input_ativo]) < 2:
                                    self.inputs[self.input_ativo] += char
                            elif self.input_ativo in ["classe", "raca"] and len(self.inputs[self.input_ativo]) < 15:
                                self.inputs[self.input_ativo] += char
        
        elif self.estado == "jogo":
            # ===== SE DIÁLOGO ESTIVER ATIVO =====
            if self.dialogo_ativo:
                if event.key == pygame.K_SPACE:
                    self.avancar_dialogo()
                elif event.key == pygame.K_ESCAPE:
                    self.fechar_dialogo()
                elif event.key == pygame.K_UP:
                    self.dialogo_indice = max(0, self.dialogo_indice - 1)
                elif event.key == pygame.K_DOWN:
                    self.dialogo_indice = min(len(self.dialogo_linhas) - 1, self.dialogo_indice + 1)
                return
            
            # ===== COMANDOS NORMAIS =====
            if event.key == pygame.K_SPACE:
                self.iniciar_combate_proximo()
            elif event.key == pygame.K_s:
                self.jogo.salvar_jogo()
                self.mensagem = "💾 Jogo salvo!"
                self.tempo_mensagem = 60
            elif event.key == pygame.K_t:
                self.realizar_teste_fisico()
            elif event.key == pygame.K_y:
                self.realizar_teste_mental()
            elif event.key == pygame.K_i:
                self.mostrar_inventario = not self.mostrar_inventario
                if self.mostrar_inventario:
                    self.mensagem = "📦 Inventário aberto"
                    self.tempo_mensagem = 30
            elif event.key == pygame.K_m:
                self.mostrar_missoes = not self.mostrar_missoes
                if self.mostrar_missoes:
                    self.mensagem = "📜 Missões abertas"
                    self.tempo_mensagem = 30
            elif event.key == pygame.K_e:
                self.interagir_npc_mais_proximo()
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
        
        elif self.estado == "combate":
            if event.key == pygame.K_1:
                self.executar_acao_combate("atacar")
            elif event.key == pygame.K_2:
                self.executar_acao_combate("defender")
            elif event.key == pygame.K_3:
                self.executar_acao_combate("fugir")
            elif event.key == pygame.K_ESCAPE:
                self.estado = "jogo"
        
        elif self.estado in ["vitoria", "derrota"]:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
    
    def handle_click(self, pos):
        x, y = pos
        
        # ===== CLIQUE NO DIÁLOGO =====
        if self.dialogo_ativo:
            # Clicou no botão de fechar
            if 850 < x < 950 and 620 < y < 670:
                self.fechar_dialogo()
            # Clicou no botão de avançar
            elif 450 < x < 550 and 620 < y < 670:
                self.avancar_dialogo()
            # Clicou em um item da loja
            elif self.dialogo_loja and 300 < x < 700:
                for i, item in enumerate(self.itens_loja):
                    if 250 + i * 60 < y < 290 + i * 60:
                        self.comprar_item(i)
            return
        
        if self.estado == "menu":
            if 350 < x < 650:
                if 250 < y < 300:
                    self.estado = "criacao"
                elif 320 < y < 370:
                    carregado = JogoController.carregar_jogo()
                    if carregado:
                        self.jogo = carregado
                        self.personagem_criado = True
                        self.posicionar_inimigos()
                        self.estado = "jogo"
                        self.mensagem = "Jogo carregado!"
                        self.tempo_mensagem = 60
        
        elif self.estado == "criacao":
            campos = [(300, 180, "nome"), (300, 230, "forca"), (300, 280, "inteligencia"),
                      (300, 330, "saude"), (300, 380, "classe"), (300, 430, "raca")]
            for cx, cy, campo in campos:
                if cx < x < cx + 400 and cy < y < cy + 30:
                    self.input_ativo = campo
            
            if 350 < x < 650 and 500 < y < 550:
                self.criar_personagem()
    
    def criar_personagem(self):
        try:
            nome = self.inputs["nome"].strip()
            if not nome:
                self.mensagem = "Digite um nome!"
                self.tempo_mensagem = 60
                return
            
            forca = int(self.inputs["forca"])
            inteligencia = int(self.inputs["inteligencia"])
            saude = int(self.inputs["saude"])
            classe = self.inputs["classe"].strip()
            raca = self.inputs["raca"].strip()
            
            if not all(3 <= v <= 18 for v in [forca, inteligencia, saude]):
                self.mensagem = "Atributos entre 3 e 18!"
                self.tempo_mensagem = 60
                return
            
            self.jogo.criar_personagem(nome, forca, inteligencia, saude, classe, raca)
            self.personagem_criado = True
            
            # ===== ADICIONA MISSÕES =====
            self.adicionar_missoes_iniciais()
            
            self.posicionar_inimigos()
            self.estado = "jogo"
            self.mensagem = "✨ Bem-vindo a Aldrath! WASD para andar, E para interagir, ESPAÇO para lutar!"
            self.tempo_mensagem = 180
            
        except Exception as e:
            self.mensagem = f"Erro: {e}"
            self.tempo_mensagem = 60
    
    def adicionar_missoes_iniciais(self):
        """Adiciona missões ao jogo"""
        # Missão 1: Falar com o Ancião
        missao1 = Missao("O Chamado de Aldrath", "Fale com o Ancião na vila", 50)
        missao1.adicionar_objetivo(Objetivo("Falar com o Ancião"))
        self.jogo.missoes.append(missao1)
        
        # Missão 2: Derrotar inimigos
        missao2 = Missao("Limpeza da Floresta", "Derrote 3 Lobo Sombrio", 75)
        missao2.adicionar_objetivo(Objetivo("Derrotar 3 Lobos (0/3)"))
        self.jogo.missoes.append(missao2)
        
        # Missão 3: Encontrar relíquia
        missao3 = Missao("A Primeira Relíquia", "Encontre a Relíquia do Fogo", 100)
        missao3.adicionar_objetivo(Objetivo("Coletar a Relíquia do Fogo"))
        self.jogo.missoes.append(missao3)
    
    def interagir_npc_mais_proximo(self):
        """Interage com o NPC mais próximo - ABRE DIÁLOGO"""
        if not self.personagem_criado:
            return
        
        for npc in self.npcs:
            dx = self.jogador_x - npc['x']
            dy = self.jogador_y - npc['y']
            distancia = (dx**2 + dy**2) ** 0.5
            
            if distancia < 60:
                # ===== ABRE O DIÁLOGO =====
                self.dialogo_ativo = True
                self.dialogo_npc = npc
                self.dialogo_indice = 0
                self.dialogo_loja = (npc['tipo'] == "comerciante")
                self.dialogo_comprando = False
                
                # Copia as linhas do diálogo
                self.dialogo_linhas = npc['dialogos'].copy()
                
                # Se for o Ancião, adiciona informações das missões
                if npc['tipo'] == "anciao":
                    self.dialogo_linhas.append("")
                    self.dialogo_linhas.append("📜 MISSÕES ATUAIS:")
                    for missao in self.jogo.missoes:
                        status = "✅" if missao.concluida else "⬜"
                        self.dialogo_linhas.append(f"  {status} {missao.titulo}")
                
                # Se for o comerciante, mostra a loja
                if npc['tipo'] == "comerciante":
                    self.dialogo_linhas.append("")
                    self.dialogo_linhas.append("🛒 ITENS DISPONÍVEIS:")
                    for i, item in enumerate(self.itens_loja):
                        self.dialogo_linhas.append(f"  {i+1}. {item.nome} - {item.valor} moedas")
                    self.dialogo_linhas.append("")
                    self.dialogo_linhas.append("Use ↑↓ para navegar, ESPAÇO para comprar")
                
                self.mensagem = f"💬 Conversando com {npc['nome']}"
                self.tempo_mensagem = 30
                return
        
        self.mensagem = "Nenhum NPC próximo! (E para interagir)"
        self.tempo_mensagem = 60
    
    def avancar_dialogo(self):
        """Avança para a próxima linha do diálogo ou fecha"""
        if self.dialogo_loja and self.dialogo_comprando:
            return
        
        self.dialogo_indice += 1
        
        # Se chegou ao fim, fecha o diálogo
        if self.dialogo_indice >= len(self.dialogo_linhas):
            self.fechar_dialogo()
            return
        
        # Se for o Ancião e a missão 1 não foi concluída, completa
        if self.dialogo_npc and self.dialogo_npc['tipo'] == "anciao":
            for missao in self.jogo.missoes:
                if missao.titulo == "O Chamado de Aldrath" and not missao.concluida:
                    missao.objetivos[0].marcar_concluido()
                    missao.verificar_conclusao()
                    if missao.concluida:
                        missao.entregar_recompensa(self.jogo.personagem_principal)
                        self.mensagem = "✅ Missão 'O Chamado de Aldrath' concluída! +50 XP"
                        self.tempo_mensagem = 90
    
    def fechar_dialogo(self):
        """Fecha o diálogo atual"""
        self.dialogo_ativo = False
        self.dialogo_npc = None
        self.dialogo_linhas = []
        self.dialogo_indice = 0
        self.dialogo_loja = False
        self.dialogo_comprando = False
        self.mensagem = "Diálogo encerrado"
        self.tempo_mensagem = 30
    
    def comprar_item(self, indice):
        """Compra um item da loja"""
        if not self.dialogo_loja or indice >= len(self.itens_loja):
            return
        
        item = self.itens_loja[indice]
        
        # Verifica se o jogador tem dinheiro (usando experiência como moeda)
        if self.jogo.personagem_principal.experiencia >= item.valor:
            self.jogo.personagem_principal.experiencia -= item.valor
            self.jogo.personagem_principal.inventario.adicionar_item(item)
            
            # Cria uma cópia do item para não remover da loja
            novo_item = item.__class__(
                item.nome, 
                item.descricao, 
                item.valor,
                getattr(item, 'quantidade_cura', 0) if hasattr(item, 'quantidade_cura') else 0
            )
            self.jogo.personagem_principal.inventario.adicionar_item(novo_item)
            
            self.mensagem = f"✅ {item.nome} comprado! (-{item.valor} moedas)"
            self.tempo_mensagem = 60
            
            # Remove o item da loja
            self.itens_loja.pop(indice)
            self.dialogo_linhas = []
            self.dialogo_linhas.append("🛒 ITENS DISPONÍVEIS:")
            for i, item_loja in enumerate(self.itens_loja):
                self.dialogo_linhas.append(f"  {i+1}. {item_loja.nome} - {item_loja.valor} moedas")
            if not self.itens_loja:
                self.dialogo_linhas.append("  (Loja vazia! Volte depois)")
            self.dialogo_linhas.append("")
            self.dialogo_linhas.append("Use ↑↓ para navegar, ESPAÇO para comprar")
        else:
            self.mensagem = f"❌ Moedas insuficientes! Preciso de {item.valor} moedas"
            self.tempo_mensagem = 60
    
    def iniciar_combate_proximo(self):
        if not self.personagem_criado or not self.inimigos_visuais:
            return
        
        inimigo_mais_proximo = None
        distancia_minima = 200
        
        for inv in self.inimigos_visuais:
            if not inv['inimigo'].esta_vivo():
                continue
            dx = self.jogador_x - inv['x']
            dy = self.jogador_y - inv['y']
            distancia = (dx**2 + dy**2) ** 0.5
            
            if distancia < distancia_minima:
                distancia_minima = distancia
                inimigo_mais_proximo = inv
        
        if inimigo_mais_proximo:
            self.combate_ativo = Combate(self.jogo.personagem_principal, inimigo_mais_proximo['inimigo'])
            self.combate_ativo.iniciar_combate()
            self.estado = "combate"
            self.mostrar_menu_combate = True
            self.texto_combate = f"⚔️ Combate contra {inimigo_mais_proximo['inimigo'].nome}!"
            self.tempo_texto_combate = 60
        else:
            self.mensagem = "Aproxime-se de um inimigo!"
            self.tempo_mensagem = 60
    
    def executar_acao_combate(self, acao):
        if not self.combate_ativo or self.combate_ativo.finalizado:
            return
        
        if acao == "atacar":
            dano = self.combate_ativo.atacante.atacar(self.combate_ativo.defensor)
            self.texto_combate = f"⚔️ Atacou! Causou {dano} de dano!"
            self.tempo_texto_combate = 60
            self.jogador_atacando = True
            self.jogador_tempo_ataque = 15
            
            if not self.combate_ativo.defensor.esta_vivo():
                self.texto_combate = f"💀 {self.combate_ativo.defensor.nome} foi derrotado!"
                self.tempo_texto_combate = 90
                self.combate_ativo.finalizado = True
                
                for inv in self.inimigos_visuais:
                    if inv['inimigo'] == self.combate_ativo.defensor:
                        inv['inimigo'].pontos_de_vida = 0
                        break
                
                self.jogo.personagem_principal.ganhar_experiencia(30)
                self.mensagem = "💪 Inimigo derrotado! +30 XP"
                self.tempo_mensagem = 60
                
                # Verifica missão de matar lobos
                for missao in self.jogo.missoes:
                    if "Limpeza da Floresta" in missao.titulo:
                        if "Lobo" in self.combate_ativo.defensor.nome:
                            if hasattr(missao.objetivos[0], 'progresso'):
                                missao.objetivos[0].progresso += 1
                            else:
                                missao.objetivos[0].progresso = 1
                            if missao.objetivos[0].progresso >= 3:
                                missao.objetivos[0].marcar_concluido()
                                missao.verificar_conclusao()
                                if missao.concluida:
                                    missao.entregar_recompensa(self.jogo.personagem_principal)
                                    self.mensagem += " 📜 Missão concluída! +75 XP"
                
                # Cria novo inimigo
                from src.models.inimigo import Inimigo
                novo = Inimigo("Lobo Sombrio", 8, 3, 6, "comum", 30)
                self.jogo.inimigos.append(novo)
                x = random.randint(100, LARGURA - 100)
                y = random.randint(100, ALTURA - 100)
                self.inimigos_visuais.append({
                    'x': x, 'y': y, 'inimigo': novo, 'cor': (150, 80, 50),
                    'direcao_x': random.choice([-1, 1]), 'direcao_y': random.choice([-1, 1]),
                    'tempo_mudanca': 0, 'tomando_dano': 0, 'tempo_ataque': 0
                })
                
                self.estado = "jogo"
                return
            
            # Inimigo contra-ataca
            dano = self.combate_ativo.defensor.atacar(self.combate_ativo.atacante)
            self.texto_combate += f" Inimigo revidou! {dano} de dano!"
            self.tempo_texto_combate = 60
            
            for inv in self.inimigos_visuais:
                if inv['inimigo'] == self.combate_ativo.defensor:
                    inv['tomando_dano'] = 10
            
            if not self.combate_ativo.atacante.esta_vivo():
                self.texto_combate = "💀 VOCÊ FOI DERROTADO!"
                self.estado = "derrota"
        
        elif acao == "defender":
            self.texto_combate = "🛡️ Defesa preparada!"
            self.tempo_texto_combate = 60
        
        elif acao == "fugir":
            if random.random() < 0.5:
                self.texto_combate = "🏃‍♂️ Você fugiu!"
                self.combate_ativo.finalizado = True
                self.estado = "jogo"
            else:
                self.texto_combate = "❌ Falha ao fugir!"
                dano = self.combate_ativo.defensor.atacar(self.combate_ativo.atacante)
                self.texto_combate += f" Inimigo atacou! {dano} de dano!"
                if not self.combate_ativo.atacante.esta_vivo():
                    self.estado = "derrota"
    
    def coletar_reliquia(self):
        """Verifica se o jogador está perto de uma relíquia"""
        for reliquia in self.reliquias:
            if reliquia['coletada']:
                continue
            
            dx = self.jogador_x - reliquia['x']
            dy = self.jogador_y - reliquia['y']
            distancia = (dx**2 + dy**2) ** 0.5
            
            if distancia < 30:
                reliquia['coletada'] = True
                self.reliquias_coletadas += 1
                self.mensagem = f"✨ {reliquia['nome']} coletada! ({self.reliquias_coletadas}/4)"
                self.tempo_mensagem = 90
                
                # Verifica missão da relíquia
                for missao in self.jogo.missoes:
                    if "Relíquia" in missao.titulo and reliquia['nome'] in missao.titulo:
                        missao.objetivos[0].marcar_concluido()
                        missao.verificar_conclusao()
                        if missao.concluida:
                            missao.entregar_recompensa(self.jogo.personagem_principal)
                            self.mensagem += " 📜 Missão concluída! +100 XP"
                
                # Verifica vitória
                if self.reliquias_coletadas >= 4:
                    self.estado = "vitoria"
                    self.mensagem = "🏆 VOCÊ COLETOU TODAS AS RELÍQUIAS! Aldrath está salvo!"
                    self.tempo_mensagem = 300
                
                return True
        return False
    
    def realizar_teste_fisico(self):
        if self.personagem_criado:
            sucesso, resultado = self.jogo.personagem_principal.realizar_teste_fisico()
            self.mensagem = f"🎲 Teste Físico: {resultado} → {'✅ SUCESSO!' if sucesso else '❌ FALHA!'}"
            self.tempo_mensagem = 60
    
    def realizar_teste_mental(self):
        if self.personagem_criado:
            sucesso, resultado = self.jogo.personagem_principal.realizar_teste_mental()
            self.mensagem = f"🎲 Teste Mental: {resultado} → {'✅ SUCESSO!' if sucesso else '❌ FALHA!'}"
            self.tempo_mensagem = 60
    
    def update(self):
        """Atualiza o jogo"""
        if self.tempo_mensagem > 0:
            self.tempo_mensagem -= 1
            if self.tempo_mensagem == 0:
                self.mensagem = ""
        
        if self.tempo_texto_combate > 0:
            self.tempo_texto_combate -= 1
        
        if self.estado == "jogo" and self.personagem_criado:
            # ===== SE DIÁLOGO ESTIVER ATIVO, NÃO MOVE INIMIGOS =====
            if self.dialogo_ativo:
                # Inimigos ficam parados durante o diálogo
                pass
            else:
                # ===== VERIFICA SE ESTÁ PERTO DE UM NPC =====
                perto_npc = False
                for npc in self.npcs:
                    dx = self.jogador_x - npc['x']
                    dy = self.jogador_y - npc['y']
                    distancia = (dx**2 + dy**2) ** 0.5
                    if distancia < 70:
                        perto_npc = True
                        break
                
                # ===== MOVIMENTO DO JOGADOR =====
                teclas = pygame.key.get_pressed()
                
                if teclas[pygame.K_w]:
                    self.jogador_y -= self.jogador_velocidade
                    self.jogador_direcao = "cima"
                if teclas[pygame.K_s]:
                    self.jogador_y += self.jogador_velocidade
                    self.jogador_direcao = "baixo"
                if teclas[pygame.K_a]:
                    self.jogador_x -= self.jogador_velocidade
                    self.jogador_direcao = "esquerda"
                if teclas[pygame.K_d]:
                    self.jogador_x += self.jogador_velocidade
                    self.jogador_direcao = "direita"
                
                self.jogador_x = max(20, min(self.jogador_x, LARGURA - 20))
                self.jogador_y = max(20, min(self.jogador_y, ALTURA - 20))
                
                # ===== COLETA RELÍQUIAS =====
                self.coletar_reliquia()
                
                # ===== INIMIGOS =====
                if not perto_npc and not self.mostrar_inventario and not self.mostrar_missoes:
                    for inv in self.inimigos_visuais:
                        if inv['inimigo'].esta_vivo():
                            dx = self.jogador_x - inv['x']
                            dy = self.jogador_y - inv['y']
                            distancia = (dx**2 + dy**2) ** 0.5
                            
                            if distancia < 300 and distancia > 0:
                                inv['x'] += (dx / distancia) * 1.5
                                inv['y'] += (dy / distancia) * 1.5
                                
                                if distancia < 40:
                                    inv['tempo_ataque'] += 1
                                    if inv['tempo_ataque'] > 30:
                                        inv['tempo_ataque'] = 0
                                        dano = inv['inimigo'].forca // 2
                                        self.jogo.personagem_principal.receber_dano(dano)
                                        self.mensagem = f"💥 {inv['inimigo'].nome} te atacou! -{dano} HP"
                                        self.tempo_mensagem = 30
                                        
                                        if not self.jogo.personagem_principal.esta_vivo():
                                            self.estado = "derrota"
                            else:
                                inv['tempo_mudanca'] += 1
                                if inv['tempo_mudanca'] > 80:
                                    inv['direcao_x'] = random.choice([-1, 1])
                                    inv['direcao_y'] = random.choice([-1, 1])
                                    inv['tempo_mudanca'] = 0
                                inv['x'] += inv['direcao_x'] * 0.5
                                inv['y'] += inv['direcao_y'] * 0.5
                            
                            inv['x'] = max(20, min(inv['x'], LARGURA - 20))
                            inv['y'] = max(20, min(inv['y'], ALTURA - 20))
                            
                            if inv['tomando_dano'] > 0:
                                inv['tomando_dano'] -= 1
                else:
                    if perto_npc and self.tempo_mensagem == 0:
                        self.mensagem = "🛡️ Área segura - os monstros não te atacam aqui!"
                        self.tempo_mensagem = 60
            
            # ===== ANIMAÇÃO DE ATAQUE =====
            if self.jogador_atacando:
                self.jogador_tempo_ataque -= 1
                if self.jogador_tempo_ataque <= 0:
                    self.jogador_atacando = False
            
            # ===== BRILHO DAS RELÍQUIAS =====
            for reliquia in self.reliquias:
                if not reliquia['coletada']:
                    reliquia['brilho'] += 0.05
            
            # ===== VERIFICA VITÓRIA/DERROTA =====
            self.jogo.verificar_vitoria()
            self.jogo.verificar_derrota()
            
            if self.jogo.estado == "vitoria":
                self.estado = "vitoria"
            elif self.jogo.estado == "derrota":
                self.estado = "derrota"
    
    def render(self):
        self.tela.fill(PRETO)
        
        if self.estado == "menu":
            self.render_menu()
        elif self.estado == "criacao":
            self.render_criacao()
        elif self.estado == "jogo":
            self.render_jogo()
        elif self.estado == "combate":
            self.render_combate()
        elif self.estado == "vitoria":
            self.render_vitoria()
        elif self.estado == "derrota":
            self.render_derrota()
        
        pygame.display.flip()
    
    def render_menu(self):
        for i in range(ALTURA):
            valor = min(50, 20 + i // 3)
            pygame.draw.line(self.tela, (20, 20, valor), (0, i), (LARGURA, i))
        
        titulo = self.fonte_grande.render("⚔️ ECOS DE ALDRATH", True, DOURADO)
        self.tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 80))
        
        subtitulo = self.fonte.render("Encontre as 4 Relíquias e sele o Véu!", True, CINZA)
        self.tela.blit(subtitulo, (LARGURA//2 - subtitulo.get_width()//2, 140))
        
        self.animacao_menu += 0.02
        y_offset = int(10 * (abs(self.animacao_menu % 4 - 2) - 1))
        
        pygame.draw.rect(self.tela, AZUL, (350, 250 + y_offset, 300, 50), border_radius=10)
        texto = self.fonte.render("🎮 NOVO JOGO", True, BRANCO)
        self.tela.blit(texto, (LARGURA//2 - texto.get_width()//2, 265 + y_offset))
        
        pygame.draw.rect(self.tela, VERDE, (350, 320 + y_offset, 300, 50), border_radius=10)
        texto = self.fonte.render("💾 CARREGAR JOGO", True, BRANCO)
        self.tela.blit(texto, (LARGURA//2 - texto.get_width()//2, 335 + y_offset))
        
        info = self.fonte.render("WASD: Andar | E: Interagir | ESPAÇO: Lutar | I: Inventário | M: Missões", True, CINZA)
        self.tela.blit(info, (LARGURA//2 - info.get_width()//2, ALTURA - 50))
    
    def render_criacao(self):
        self.tela.fill((20, 20, 40))
        titulo = self.fonte_grande.render("📜 CRIAR PERSONAGEM", True, DOURADO)
        self.tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 30))
        
        campos = [("Nome", 180, "nome"), ("Força (3-18)", 230, "forca"),
                  ("Inteligência (3-18)", 280, "inteligencia"), ("Saúde (3-18)", 330, "saude"),
                  ("Classe (Guerreiro/Mago/Ladino)", 380, "classe"),
                  ("Raça (Humano/Elfo/Anão)", 430, "raca")]
        
        for label, y, key in campos:
            texto = self.fonte.render(label + ":", True, BRANCO)
            self.tela.blit(texto, (200, y))
            cor = DOURADO if self.input_ativo == key else CINZA
            pygame.draw.rect(self.tela, cor, (400, y-5, 350, 30), 2, border_radius=5)
            valor = self.fonte.render(self.inputs[key], True, BRANCO)
            self.tela.blit(valor, (410, y))
        
        pygame.draw.rect(self.tela, VERDE, (350, 500, 300, 50), border_radius=10)
        texto = self.fonte.render("⚔️ CRIAR PERSONAGEM", True, BRANCO)
        self.tela.blit(texto, (LARGURA//2 - texto.get_width()//2, 515))
        
        ajuda = self.fonte.render("TAB: navegar | ENTER: confirmar | ESC: cancelar", True, CINZA)
        self.tela.blit(ajuda, (LARGURA//2 - ajuda.get_width()//2, ALTURA - 30))
    
    def render_jogo(self):
        if not self.personagem_criado:
            return
        
        # ===== FUNDO =====
        for x in range(0, LARGURA, 40):
            pygame.draw.line(self.tela, (30, 30, 30), (x, 0), (x, ALTURA))
        for y in range(0, ALTURA, 40):
            pygame.draw.line(self.tela, (30, 30, 30), (0, y), (LARGURA, y))
        
        # ===== RELÍQUIAS =====
        for reliquia in self.reliquias:
            if not reliquia['coletada']:
                x = reliquia['x']
                y = reliquia['y']
                
                brilho = int(50 * (1 + abs(reliquia['brilho'] % 4 - 2) - 1))
                cor = (min(255, reliquia['cor'][0] + brilho), 
                       min(255, reliquia['cor'][1] + brilho), 
                       min(255, reliquia['cor'][2] + brilho))
                
                for raio in range(25, 0, -5):
                    alpha = 100 - raio * 3
                    s = pygame.Surface((raio*2, raio*2), pygame.SRCALPHA)
                    pygame.draw.circle(s, (*reliquia['cor'][:3], alpha), (raio, raio), raio)
                    self.tela.blit(s, (x - raio, y - raio))
                
                pygame.draw.circle(self.tela, cor, (x, y), 12)
                pygame.draw.circle(self.tela, BRANCO, (x, y), 8)
                
                nome = self.fonte_pequena.render(reliquia['nome'], True, reliquia['cor'])
                self.tela.blit(nome, (x - nome.get_width()//2, y - 35))
        
        # ===== NPCS =====
        for npc in self.npcs:
            x, y = npc['x'], npc['y']
            
            pygame.draw.circle(self.tela, npc['cor'], (x, y), npc['raio'])
            pygame.draw.circle(self.tela, BRANCO, (x, y), npc['raio'], 2)
            
            nome = self.fonte_pequena.render(npc['nome'], True, BRANCO)
            self.tela.blit(nome, (x - nome.get_width()//2, y - 35))
            
            dx = self.jogador_x - x
            dy = self.jogador_y - y
            if (dx**2 + dy**2) ** 0.5 < 60:
                texto = self.fonte_pequena.render("Pressione E", True, AMARELO)
                self.tela.blit(texto, (x - texto.get_width()//2, y + 30))
        
        # ===== INIMIGOS =====
        for inv in self.inimigos_visuais:
            if inv['inimigo'].esta_vivo():
                cor = BRANCO if inv['tomando_dano'] > 0 else inv['cor']
                
                if "Lobo" in inv['inimigo'].nome:
                    pygame.draw.ellipse(self.tela, cor, (inv['x'] - 15, inv['y'] - 10, 30, 20))
                elif "Espectro" in inv['inimigo'].nome:
                    s = pygame.Surface((30, 30), pygame.SRCALPHA)
                    s.fill((*cor, 100))
                    self.tela.blit(s, (inv['x'] - 15, inv['y'] - 15))
                    pygame.draw.circle(self.tela, cor, (inv['x'], inv['y']), 15)
                else:
                    pygame.draw.rect(self.tela, cor, (inv['x'] - 15, inv['y'] - 15, 30, 30))
                
                vida = inv['inimigo'].pontos_de_vida / inv['inimigo'].pontos_de_vida_max
                pygame.draw.rect(self.tela, VERMELHO, (inv['x'] - 20, inv['y'] - 30, 40, 4))
                pygame.draw.rect(self.tela, VERDE, (inv['x'] - 20, inv['y'] - 30, 40 * vida, 4))
                
                nome = self.fonte_pequena.render(inv['inimigo'].nome, True, VERMELHO)
                self.tela.blit(nome, (inv['x'] - nome.get_width()//2, inv['y'] - 45))
        
        # ===== JOGADOR =====
        pygame.draw.ellipse(self.tela, (0, 0, 0, 50), (self.jogador_x - 10, self.jogador_y + 12, 20, 8))
        
        if self.jogador_atacando:
            pygame.draw.circle(self.tela, AMARELO, (self.jogador_x, self.jogador_y), 25)
        
        pygame.draw.circle(self.tela, (200, 180, 150), (self.jogador_x, self.jogador_y - 10), 12)
        pygame.draw.rect(self.tela, AZUL, (self.jogador_x - 10, self.jogador_y + 2, 20, 25))
        
        if self.jogador_direcao == "direita":
            pygame.draw.circle(self.tela, BRANCO, (self.jogador_x + 3, self.jogador_y - 12), 4)
            pygame.draw.circle(self.tela, PRETO, (self.jogador_x + 5, self.jogador_y - 12), 2)
        elif self.jogador_direcao == "esquerda":
            pygame.draw.circle(self.tela, BRANCO, (self.jogador_x - 3, self.jogador_y - 12), 4)
            pygame.draw.circle(self.tela, PRETO, (self.jogador_x - 5, self.jogador_y - 12), 2)
        else:
            pygame.draw.circle(self.tela, BRANCO, (self.jogador_x - 5, self.jogador_y - 12), 4)
            pygame.draw.circle(self.tela, BRANCO, (self.jogador_x + 5, self.jogador_y - 12), 4)
            pygame.draw.circle(self.tela, PRETO, (self.jogador_x - 5, self.jogador_y - 12), 2)
            pygame.draw.circle(self.tela, PRETO, (self.jogador_x + 5, self.jogador_y - 12), 2)
        
        if self.personagem_criado:
            p = self.jogo.personagem_principal
            vida = p.pontos_de_vida / p.pontos_de_vida_max
            pygame.draw.rect(self.tela, VERMELHO, (self.jogador_x - 20, self.jogador_y - 30, 40, 4))
            pygame.draw.rect(self.tela, VERDE, (self.jogador_x - 20, self.jogador_y - 30, 40 * vida, 4))
            
            nome = self.fonte_pequena.render(p.nome, True, BRANCO)
            self.tela.blit(nome, (self.jogador_x - nome.get_width()//2, self.jogador_y - 45))
        
        # ===== HUD =====
        self.render_hud()
        
        # ===== INVENTÁRIO (se aberto) =====
        if self.mostrar_inventario:
            self.render_inventario()
        
        # ===== MISSÕES (se aberto) =====
        if self.mostrar_missoes:
            self.render_missoes()
        
        # ===== DIÁLOGO (se ativo) =====
        if self.dialogo_ativo:
            self.render_dialogo()
        
        # ===== MENSAGEM =====
        if self.mensagem and self.tempo_mensagem > 0 and not self.dialogo_ativo:
            msg = self.fonte.render(self.mensagem, True, AMARELO)
            self.tela.blit(msg, (LARGURA//2 - msg.get_width()//2, ALTURA - 50))
        
        # ===== CONTADOR DE RELÍQUIAS =====
        texto_rel = self.fonte.render(f"✨ Relíquias: {self.reliquias_coletadas}/4", True, DOURADO)
        self.tela.blit(texto_rel, (LARGURA - 200, 10))
    
    def render_dialogo(self):
        """Renderiza a caixa de diálogo"""
        # Fundo da caixa de diálogo
        s = pygame.Surface((800, 250), pygame.SRCALPHA)
        s.fill((0, 0, 0, 230))
        self.tela.blit(s, (100, ALTURA//2 - 100))
        
        # Borda
        pygame.draw.rect(self.tela, DOURADO, (100, ALTURA//2 - 100, 800, 250), 3, border_radius=10)
        
        # Nome do NPC
        if self.dialogo_npc:
            nome = self.fonte_grande.render(self.dialogo_npc['nome'], True, DOURADO)
            self.tela.blit(nome, (130, ALTURA//2 - 80))
        
        # Linha separadora
        pygame.draw.line(self.tela, CINZA, (130, ALTURA//2 - 50), (850, ALTURA//2 - 50), 1)
        
        # Texto do diálogo
        y = ALTURA//2 - 30
        for i, linha in enumerate(self.dialogo_linhas):
            cor = BRANCO
            if linha.startswith("📜") or linha.startswith("🛒"):
                cor = DOURADO
            elif linha.startswith("  ✅"):
                cor = VERDE
            elif linha.startswith("  ⬜"):
                cor = CINZA
            elif linha.startswith("  "):
                cor = CINZA_CLARO
            
            # Só mostra as linhas até o índice atual
            if i <= self.dialogo_indice:
                texto = self.fonte.render(linha, True, cor)
                self.tela.blit(texto, (140, y))
                y += 28
        
        # Botões de navegação
        # Botão Avançar
        pygame.draw.rect(self.tela, AZUL, (450, ALTURA//2 + 120, 100, 35), border_radius=8)
        texto = self.fonte.render("▶ Avançar", True, BRANCO)
        self.tela.blit(texto, (470, ALTURA//2 + 126))
        
        # Botão Fechar
        pygame.draw.rect(self.tela, VERMELHO, (600, ALTURA//2 + 120, 100, 35), border_radius=8)
        texto = self.fonte.render("✕ Fechar", True, BRANCO)
        self.tela.blit(texto, (625, ALTURA//2 + 126))
        
        # Ajuda
        ajuda = self.fonte_pequena.render("ESPAÇO: Avançar | ESC: Fechar | ↑↓: Navegar", True, CINZA)
        self.tela.blit(ajuda, (LARGURA//2 - ajuda.get_width()//2, ALTURA//2 + 170))
    
    def render_hud(self):
        if not self.personagem_criado:
            return
        
        p = self.jogo.personagem_principal
        
        s = pygame.Surface((300, 180), pygame.SRCALPHA)
        s.fill((0, 0, 0, 180))
        self.tela.blit(s, (10, 10))
        
        y = 20
        info = [
            f"⚔️ {p.nome} (Nv.{p.nivel})",
            f"❤️ HP: {p.pontos_de_vida}/{p.pontos_de_vida_max}",
            f"💪 Força: {p.forca}  🧠 Int: {p.inteligencia}  ❤️ Saúde: {p.saude}",
            f"⭐ XP: {p.experiencia}/{p.experiencia_proximo_nivel}",
            f"🎯 Inimigos: {len([i for i in self.inimigos_visuais if i['inimigo'].esta_vivo()])}",
            f"📦 Itens: {len(p.inventario.itens)}"
        ]
        
        for texto in info:
            cor = VERDE if "HP:" in texto else (DOURADO if "Nv." in texto else BRANCO)
            render = self.fonte_media.render(texto, True, cor)
            self.tela.blit(render, (20, y))
            y += 26
        
        controles = "WASD: Andar | E: Interagir | ESPAÇO: Lutar | I: Inventário | M: Missões"
        ctrl = self.fonte_pequena.render(controles, True, CINZA)
        self.tela.blit(ctrl, (LARGURA//2 - ctrl.get_width()//2, ALTURA - 30))
    
    def render_inventario(self):
        """Renderiza a tela de inventário"""
        s = pygame.Surface((400, 300), pygame.SRCALPHA)
        s.fill((0, 0, 0, 220))
        self.tela.blit(s, (LARGURA//2 - 200, ALTURA//2 - 150))
        
        titulo = self.fonte.render("📦 INVENTÁRIO", True, DOURADO)
        self.tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, ALTURA//2 - 130))
        
        p = self.jogo.personagem_principal
        
        y = ALTURA//2 - 90
        if not p.inventario.itens:
            texto = self.fonte.render("(Vazio)", True, CINZA)
            self.tela.blit(texto, (LARGURA//2 - texto.get_width()//2, y + 50))
        else:
            for item in p.inventario.itens[:5]:
                texto = self.fonte.render(f"• {item.nome} - {item.descricao}", True, BRANCO)
                self.tela.blit(texto, (LARGURA//2 - texto.get_width()//2, y))
                y += 30
        
        fechar = self.fonte.render("Pressione I para fechar", True, CINZA)
        self.tela.blit(fechar, (LARGURA//2 - fechar.get_width()//2, ALTURA//2 + 110))
    
    def render_missoes(self):
        """Renderiza a tela de missões"""
        s = pygame.Surface((450, 300), pygame.SRCALPHA)
        s.fill((0, 0, 0, 220))
        self.tela.blit(s, (LARGURA//2 - 225, ALTURA//2 - 150))
        
        titulo = self.fonte.render("📜 MISSÕES", True, DOURADO)
        self.tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, ALTURA//2 - 130))
        
        y = ALTURA//2 - 90
        for missao in self.jogo.missoes:
            status = "✅" if missao.concluida else "⬜"
            cor = VERDE if missao.concluida else BRANCO
            texto = self.fonte.render(f"{status} {missao.titulo}", True, cor)
            self.tela.blit(texto, (LARGURA//2 - texto.get_width()//2, y))
            y += 25
            
            if not missao.concluida:
                for obj in missao.objetivos:
                    status_obj = "✓" if obj.concluido else "○"
                    cor_obj = VERDE if obj.concluido else CINZA
                    texto_obj = self.fonte_pequena.render(f"  {status_obj} {obj.descricao}", True, cor_obj)
                    self.tela.blit(texto_obj, (LARGURA//2 - texto_obj.get_width()//2 + 10, y))
                    y += 20
        
        fechar = self.fonte.render("Pressione M para fechar", True, CINZA)
        self.tela.blit(fechar, (LARGURA//2 - fechar.get_width()//2, ALTURA//2 + 110))
    
    def render_combate(self):
        for i in range(ALTURA):
            cor = (40, 0, 0) if i % 2 == 0 else (30, 0, 0)
            pygame.draw.line(self.tela, cor, (0, i), (LARGURA, i))
        
        titulo = self.fonte_grande.render("⚔️ COMBATE", True, VERMELHO)
        self.tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 50))
        
        if self.combate_ativo:
            atacante = self.combate_ativo.atacante
            defensor = self.combate_ativo.defensor
            
            info = f"🧙 {atacante.nome} - HP: {atacante.pontos_de_vida}"
            self.tela.blit(self.fonte.render(info, True, AZUL), (100, 150))
            
            vs = self.fonte_grande.render("⚡ VS ⚡", True, DOURADO)
            self.tela.blit(vs, (LARGURA//2 - vs.get_width()//2, 180))
            
            info = f"👹 {defensor.nome} - HP: {defensor.pontos_de_vida}"
            self.tela.blit(self.fonte.render(info, True, VERMELHO), (LARGURA - 300, 150))
            
            turno = self.fonte.render(f"Turno: {self.combate_ativo.turno}", True, CINZA)
            self.tela.blit(turno, (LARGURA//2 - turno.get_width()//2, 250))
            
            if self.texto_combate and self.tempo_texto_combate > 0:
                msg = self.fonte.render(self.texto_combate, True, AMARELO)
                self.tela.blit(msg, (LARGURA//2 - msg.get_width()//2, 300))
            
            if not self.combate_ativo.finalizado and self.mostrar_menu_combate:
                y_base = 400
                opcoes = [("1", "⚔️ ATACAR", VERMELHO), ("2", "🛡️ DEFENDER", AZUL), ("3", "🏃 FUGIR", CINZA)]
                
                for tecla, nome, cor in opcoes:
                    pygame.draw.rect(self.tela, (50, 50, 50), (350, y_base, 300, 50), border_radius=10)
                    texto = self.fonte.render(f"{tecla}. {nome}", True, cor)
                    self.tela.blit(texto, (400, y_base + 12))
                    y_base += 60
                
                ajuda = self.fonte.render("Pressione 1, 2 ou 3 para agir", True, CINZA)
                self.tela.blit(ajuda, (LARGURA//2 - ajuda.get_width()//2, ALTURA - 30))
        
        if self.combate_ativo and self.combate_ativo.finalizado and self.tempo_texto_combate <= 0:
            if self.estado != "derrota" and self.estado != "vitoria":
                self.estado = "jogo"
    
    def render_vitoria(self):
        self.tela.fill(PRETO)
        for _ in range(50):
            x = random.randint(0, LARGURA)
            y = random.randint(0, ALTURA)
            cor = random.choice([VERDE, VERMELHO, AZUL, AMARELO, DOURADO, ROXO])
            pygame.draw.circle(self.tela, cor, (x, y), random.randint(2, 8))
        
        texto = self.fonte_grande.render("🏆 VITÓRIA!", True, DOURADO)
        self.tela.blit(texto, (LARGURA//2 - texto.get_width()//2, 150))
        
        texto2 = self.fonte.render("Você coletou todas as 4 Relíquias Sagradas!", True, BRANCO)
        self.tela.blit(texto2, (LARGURA//2 - texto2.get_width()//2, 250))
        
        texto3 = self.fonte.render("O Véu foi selado! Aldrath está salvo!", True, BRANCO)
        self.tela.blit(texto3, (LARGURA//2 - texto3.get_width()//2, 300))
        
        texto4 = self.fonte.render("Pressione ESC para sair", True, CINZA)
        self.tela.blit(texto4, (LARGURA//2 - texto4.get_width()//2, 400))
    
    def render_derrota(self):
        self.tela.fill(PRETO)
        for _ in range(40):
            x = random.randint(0, LARGURA)
            y = random.randint(0, ALTURA)
            cor = (random.randint(100, 200), 0, 0)
            pygame.draw.circle(self.tela, cor, (x, y), random.randint(2, 8))
        
        texto = self.fonte_grande.render("💀 DERROTA!", True, VERMELHO)
        self.tela.blit(texto, (LARGURA//2 - texto.get_width()//2, 200))
        
        texto2 = self.fonte.render("Seu personagem caiu em batalha...", True, BRANCO)
        self.tela.blit(texto2, (LARGURA//2 - texto2.get_width()//2, 300))
        
        texto3 = self.fonte.render("Pressione ESC para sair", True, CINZA)
        self.tela.blit(texto3, (LARGURA//2 - texto3.get_width()//2, 400))

if __name__ == "__main__":
    jogo = JogoVisual()
    jogo.executar()