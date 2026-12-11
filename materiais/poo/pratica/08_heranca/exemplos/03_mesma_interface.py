# Herança e especialização — mesma interface
# Objetivo: Usar herança quando existe uma relação coerente de substituição.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# 5
# 2

class Entrega:
    """Fornece um prazo didático em dias inteiros positivos."""

    def prazo_dias(self):
        """Retorna o prazo padrão."""
        return 5


class EntregaExpressa(Entrega):
    """Especializa a entrega mantendo o contrato de consulta."""

    def prazo_dias(self):
        """Retorna um prazo menor neste cenário didático."""
        return 2

for entrega in [Entrega(), EntregaExpressa()]:
    print(entrega.prazo_dias())
