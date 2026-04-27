
class Nodo:
    def __init__(self, sigla, nome_estado):
        self.sigla = sigla
        self.nome_estado = nome_estado
        self.proximo = None

class TabelaHash:
    def __init__(self):
        self.tabela = [None] * 10  # 10 posições

    def funcao_hash(self, sigla):
        if sigla == "DF":
            return 7
        return (ord(sigla[0]) + ord(sigla[1])) % 10

    def inserir(self, sigla, nome_estado):
        posicao = self.funcao_hash(sigla)
        novo_nodo = Nodo(sigla, nome_estado)

        novo_nodo.proximo = self.tabela[posicao]
        self.tabela[posicao] = novo_nodo

    def imprimir(self):
        for i in range(10):
            atual = self.tabela[i]
            print(f"{i}: ", end="")

            while atual:
                print(f"{atual.sigla}->", end="")
                atual = atual.proximo

            print("None")

hash_table = TabelaHash()

estados = [
    ("AC", "Acre"), ("AL", "Alagoas"), ("AP", "Amapá"), ("AM", "Amazonas"),
    ("BA", "Bahia"), ("CE", "Ceará"), ("DF", "Distrito Federal"),
    ("ES", "Espírito Santo"), ("GO", "Goiás"), ("MA", "Maranhão"),
    ("MT", "Mato Grosso"), ("MS", "Mato Grosso do Sul"),
    ("MG", "Minas Gerais"), ("PA", "Pará"), ("PB", "Paraíba"),
    ("PR", "Paraná"), ("PE", "Pernambuco"), ("PI", "Piauí"),
    ("RJ", "Rio de Janeiro"), ("RN", "Rio Grande do Norte"),
    ("RS", "Rio Grande do Sul"), ("RO", "Rondônia"),
    ("RR", "Roraima"), ("SC", "Santa Catarina"),
    ("SP", "São Paulo"), ("SE", "Sergipe"), ("TO", "Tocantins")
]

for sigla, nome in estados:
    hash_table.inserir(sigla, nome)

hash_table.inserir("NR", "Nalberto Rios")

hash_table.imprimir()


