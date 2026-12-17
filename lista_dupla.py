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

    def inserir_fim_0049(self, valor):
        novo = No(valor)

        if self.fim is None:
            self.inicio = novo
            self.fim = novo
        else:
            self.fim.prox = novo
            novo.ant = self.fim
            self.fim = novo

        self.tamanho += 1

    def remover_inicio_0049(self):
        if self.inicio is None:
            return None

        valor = self.inicio.valor

        if self.inicio is self.fim:
            self.inicio = None
            self.fim = None
        else:
            self.inicio = self.inicio.prox
            self.inicio.ant = None

        self.tamanho -= 1

        return valor

    def remover_fim_0049(self):
        if self.fim is None:
            return None

        valor = self.fim.valor

        if self.inicio is self.fim:
            self.inicio = None
            self.fim = None
        else:
            self.fim = self.fim.ant
            self.fim.prox = None

        self.tamanho -= 1

        return valor

    def buscar_0049(self, valor):
        atual = self.inicio

        while atual is not None:
            if atual.valor == valor:
                return atual

            atual = atual.prox

        return None

    
    def remover_valor_0049(self, valor):
        atual = self.buscar_0049(valor)

        if atual is None:
            return False

        if atual is self.inicio:
            self.remover_inicio_0049()

        elif atual is self.fim:
            self.remover_fim_0049()

        else:
            atual.ant.prox = atual.prox
            atual.prox.ant = atual.ant

            self.tamanho -= 1

        return True


    def liberar_0049(self):
        atual = self.inicio

        while atual is not None:
            proximo = atual.prox

            atual.prox = None
            atual.ant = None

            atual = proximo

        self.inicio = None
        self.fim = None
        self.tamanho = 0



if __name__ == "__main__":

    # Testando a inserção no início da lista
    lista = ListaDupla()
    lista.inserir_inicio_0049(10)
    print(lista.inicio.valor, lista.fim.valor, lista.tamanho) 
    lista.inserir_inicio_0049(20)
    print(lista.inicio.valor, lista.fim.valor, lista.tamanho)

    # Testando a inserção no fim da lista
    lista2 = ListaDupla()
    lista2.inserir_fim_0049(10)
    lista2.inserir_fim_0049(20)
    print(lista2.inicio.valor, lista2.fim.valor, lista2.tamanho)  # esperado: 10 20 2

    # Testando a remoção do início da lista
    lista3 = ListaDupla()
    lista3.inserir_inicio_0049(10)
    lista3.inserir_inicio_0049(20)
    print(lista3.remover_inicio_0049())  # esperado: 20
    print(lista3.inicio.valor, lista3.fim.valor, lista3.tamanho) # esperado: 10 10 1
    print(lista3.remover_inicio_0049())  # esperado: 10
    print(lista3.inicio, lista3.fim, lista3.tamanho) # esperado: None None 0

    # Testando a remoção do fim da lista
    lista4 = ListaDupla()
    lista4.inserir_fim_0049(10)
    lista4.inserir_fim_0049(20)
    print(lista4.remover_fim_0049())  # esperado: 20
    print(lista4.inicio.valor, lista4.fim.valor, lista4.tamanho) # esperado: 10 10 1
    print(lista4.remover_fim_0049())  # esperado: 10
    print(lista4.inicio, lista4.fim, lista4.tamanho) # esperado: None None 0


    # Testando buscar um valor na lista
    lista5 = ListaDupla()
    lista5.inserir_fim_0049(10)
    lista5.inserir_fim_0049(20)
    no = lista5.buscar_0049(20)
    print(no.valor if no else None)  # esperado: 20
    print(lista5.buscar_0049(99))  # esperado: None
    print(ListaDupla().buscar_0049(10))  # esperado: None

    # Testando a remoção de um valor específico
    lista6 = ListaDupla()
    lista6.inserir_fim_0049(10)
    lista6.inserir_fim_0049(20)
    lista6.inserir_fim_0049(30)
    # Removendo o elemento do meio
    print(lista6.remover_valor_0049(20))  # esperado: True
    # Conferindo os elementos restantes
    print(lista6.inicio.valor, lista6.fim.valor, lista6.tamanho) # esperado: 10 30 2
    # Removendo o elemento do início
    print(lista6.remover_valor_0049(10))  # esperado: True
    print(lista6.inicio.valor, lista6.fim.valor, lista6.tamanho) # esperado: 30 30 1
    # Removendo o elemento do fim
    print(lista6.remover_valor_0049(30))  # esperado: True
    print(lista6.inicio, lista6.fim, lista6.tamanho) # esperado: None None 0
    # Tentando remover um valor inexistente
    print(lista6.remover_valor_0049(99))  # esperado: False

    # Testando a liberação da lista
    lista7 = ListaDupla()
    lista7.inserir_fim_0049(10)
    lista7.inserir_fim_0049(20)
    lista7.inserir_fim_0049(30)
    lista7.liberar_0049()
    print(lista7.inicio, lista7.fim, lista7.tamanho) # esperado: None None 0
    # Testando com a lista vazia
    ListaDupla().liberar_0049()