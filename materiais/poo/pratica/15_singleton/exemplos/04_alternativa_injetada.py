# Singleton: uma instância e suas consequências — alternativa injetada
# Objetivo: Compreender compartilhamento controlado, inicialização única e alternativas ao estado global.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# False claro escuro

class Configuracao:
    """Singleton didático: processo único, sem concorrência nem subclasses."""
    _instancia = None
    def __new__(cls, tema="claro"):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia
    def __init__(self, tema="claro"):
        if getattr(self, "_inicializada", False):
            return
        self.tema = tema
        self._inicializada = True

class ConfiguracaoComum:
    def __init__(self, tema):
        self.tema = tema

a = ConfiguracaoComum("claro")
b = ConfiguracaoComum("escuro")
print(a is b, a.tema, b.tema)
