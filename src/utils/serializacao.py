import json
import pickle

class Serializador:
    """Utilitário para serialização de dados do jogo"""
    
    @staticmethod
    def salvar_json(dados, arquivo):
        """Salva dados em formato JSON"""
        with open(arquivo, 'w', encoding='utf-8') as f:
            json.dump(dados, f, ensure_ascii=False, indent=2, default=str)
    
    @staticmethod
    def carregar_json(arquivo):
        """Carrega dados de um arquivo JSON"""
        try:
            with open(arquivo, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return None
    
    @staticmethod
    def salvar_pickle(objeto, arquivo):
        """Salva um objeto usando pickle"""
        with open(arquivo, 'wb') as f:
            pickle.dump(objeto, f)
    
    @staticmethod
    def carregar_pickle(arquivo):
        """Carrega um objeto usando pickle"""
        try:
            with open(arquivo, 'rb') as f:
                return pickle.load(f)
        except FileNotFoundError:
            return None