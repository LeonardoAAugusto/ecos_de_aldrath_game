# ⚔️ Ecos de Aldrath

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://python.org)
[![Pygame Version](https://img.shields.io/badge/pygame-2.5.2-green.svg)](https://pygame.org)

> Um RPG de fantasia medieval onde você deve recuperar relíquias sagradas e selar o Véu antes que o reino de Aldrath seja consumido pelas trevas.

---

## 📖 Sobre o Jogo

### História
Há cem anos, os Guardiões de Aldrath selaram o Véu usando quatro relíquias sagradas. Com o tempo, as relíquias foram perdidas, roubadas ou escondidas em masmorras perigosas. Recentemente, fendas voltaram a se abrir e criaturas sombrias invadem as terras. Você é um aventureiro convocado para recuperar as relíquias e fechar o Véu antes que Aldrath seja consumido.

### Objetivo Principal
Explorar o mundo, cumprir missões, derrotar inimigos e recolher as quatro relíquias sagradas para selar o Véu novamente.

### Condições de Vitória/Derrota
- 🏆 **Vitória**: Todas as relíquias são reunidas e entregues no Santuário Central
- 💀 **Derrota**: Seu personagem perde todos os pontos de vida

---

## 🎮 Classes e Raças

### Classes Jogáveis
| Classe | Foco | Bônus |
|--------|------|-------|
| ⚔️ **Guerreiro** | Força e combate corpo a corpo | +3 Força |
| 🧙 **Mago** | Inteligência e magias | +3 Inteligência |
| 🗡️ **Ladino** | Agilidade e furtividade | +1 Força, +1 Inteligência |

### Raças Disponíveis
| Raça | Bônus |
|------|-------|
| 🧝 **Elfo** | +2 Inteligência |
| 🪓 **Anão** | +2 Saúde |
| 👤 **Humano** | +1 Força |

---

## 🎲 Sistema de Testes (3d6)

Todo teste de habilidade usa **três dados de seis faces (3d6)**:

1. O jogador lança 3 dados de 6 faces
2. O resultado total estará entre 3 e 18
3. **Sucesso**: Resultado **MENOR** que o NH (Nível de Habilidade)
4. **Falha**: Resultado **IGUAL ou MAIOR** que o NH
