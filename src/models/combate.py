class Combate:
    """Representa um combate entre dois personagens"""
    
    def __init__(self, atacante, defensor):
        self.atacante = atacante
        self.defensor = defensor
        self.turno = 0
        self.finalizado = False
    
    def iniciar_combate(self):
        """Inicia o combate"""
        self.turno = 0
        self.finalizado = False
    
    def executar_turno(self):
        """Executa um turno de combate"""
        if self.finalizado:
            return
        
        self.turno += 1
        
        # Atacante ataca defensor
        dano_atacante = self.atacante.atacar(self.defensor)
        
        # Verifica se defensor morreu
        if not self.defensor.esta_vivo():
            self.finalizado = True
            return
        
        # Defensor ataca atacante (se vivo)
        dano_defensor = self.defensor.atacar(self.atacante)
        
        # Verifica se atacante morreu
        if not self.atacante.esta_vivo():
            self.finalizado = True
    
    def finalizar_combate(self):
        """Finaliza o combate"""
        self.finalizado = True
    
    def get_vencedor(self):
        """Retorna o vencedor do combate"""
        if not self.finalizado:
            return None
        if not self.defensor.esta_vivo():
            return self.atacante
        if not self.atacante.esta_vivo():
            return self.defensor
        return None