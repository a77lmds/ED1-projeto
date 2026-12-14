# Trabalho de Recuperação - Estruturas de Dados I
# Amanda Lemos - Matrícula 0049

class No:
    def __init__(self, valor):
        self.valor = valor
        self.prox = None   # aponta para o próximo nó (ou None se for o último)
        self.ant = None    # aponta para o nó anterior (ou None se for o primeiro)


class ListaDupla:
    def __init__(self):
        self.inicio = None  # primeiro nó da lista
        self.fim = None     # último nó da lista
        self.tamanho = 0    # o enunciado exige contar os elementos

    def inserir_inicio_0049(self, valor):
        novo = No(valor)

        if self.inicio is None:
            self.inicio = novo
            self.fim = novo
        else:
            novo.prox = self.inicio
            self.inicio.ant = novo
            self.inicio = novo

        self.tamanho += 1

if __name__ == "__main__":
    lista = ListaDupla()
    lista.inserir_inicio_0049(10)
    print(lista.inicio.valor, lista.fim.valor, lista.tamanho) 
    lista.inserir_inicio_0049(20)
    print(lista.inicio.valor, lista.fim.valor, lista.tamanho)

