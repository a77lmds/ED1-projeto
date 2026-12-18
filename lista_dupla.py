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
        self.tamanho = 0   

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
    lista.inserir_inicio_0049(14)
    print(lista.inicio.valor, lista.fim.valor, lista.tamanho)
    print()

    # Testando a inserção no fim da lista
    lista2 = ListaDupla()
    lista2.inserir_fim_0049(10)
    lista2.inserir_fim_0049(14)
    print(lista2.inicio.valor, lista2.fim.valor, lista2.tamanho) 
    print()

    # Testando a remoção do início da lista
    lista3 = ListaDupla()
    lista3.inserir_inicio_0049(10)
    lista3.inserir_inicio_0049(14)
    print(lista3.remover_inicio_0049()) 
    print(lista3.inicio.valor, lista3.fim.valor, lista3.tamanho) 
    print(lista3.remover_inicio_0049()) 
    print(lista3.inicio, lista3.fim, lista3.tamanho) 
    print()

    # Testando a remoção do fim da lista
    lista4 = ListaDupla()
    lista4.inserir_fim_0049(10)
    lista4.inserir_fim_0049(14)
    print(lista4.remover_fim_0049())  
    print(lista4.inicio.valor, lista4.fim.valor, lista4.tamanho) 
    print(lista4.remover_fim_0049())  
    print(lista4.inicio, lista4.fim, lista4.tamanho) 
    print()

    # Testando buscar um valor na lista
    lista5 = ListaDupla()
    lista5.inserir_fim_0049(10)
    lista5.inserir_fim_0049(14)
    no = lista5.buscar_0049(14)
    print(no.valor if no else None)  
    print(lista5.buscar_0049(99))  
    print(ListaDupla().buscar_0049(10))  
    print()

    # Testando a remoção de um valor específico
    lista6 = ListaDupla()
    lista6.inserir_fim_0049(10)
    lista6.inserir_fim_0049(14)
    lista6.inserir_fim_0049(19)
    print()

    # Removendo o elemento do meio
    print(lista6.remover_valor_0049(14))  
    # Conferindo os elementos restantes
    print(lista6.inicio.valor, lista6.fim.valor, lista6.tamanho) 
    # Removendo o elemento do início
    print(lista6.remover_valor_0049(10))  
    print(lista6.inicio.valor, lista6.fim.valor, lista6.tamanho) 
    # Removendo o elemento do fim
    print(lista6.remover_valor_0049(19))  
    print(lista6.inicio, lista6.fim, lista6.tamanho) 
    # Tentando remover um valor inexistente
    print(lista6.remover_valor_0049(99))  
    print()

    # Testando a liberação da lista
    lista7 = ListaDupla()
    lista7.inserir_fim_0049(10)
    lista7.inserir_fim_0049(14)
    lista7.inserir_fim_0049(19)
    lista7.liberar_0049()
    print(lista7.inicio, lista7.fim, lista7.tamanho)
    print()

    # Testando com a lista vazia
    ListaDupla().liberar_0049()
