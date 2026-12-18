from lista_dupla import ListaDupla


class Deque:
    def __init__(self):
        self.lista = ListaDupla()

    def inserir_frente_0049(self, valor):
        self.lista.inserir_inicio_0049(valor)

    def inserir_tras_0049(self, valor):
        self.lista.inserir_fim_0049(valor)

    def remover_frente_0049(self):
        return self.lista.remover_inicio_0049()

    def remover_tras_0049(self):
        return self.lista.remover_fim_0049()

if __name__ == "__main__":

    deque = Deque()

    # Inserindo elementos
    deque.inserir_frente_0049(10)
    deque.inserir_tras_0049(10)
    deque.inserir_frente_0049(14)
    deque.inserir_tras_0049(19)


    # Removendo pelas duas extremidades
    print(deque.remover_frente_0049())  
    print(deque.remover_tras_0049())    

    print(deque.remover_frente_0049())  
    print(deque.remover_tras_0049())    

    # Estado final
    print(deque.lista.inicio, deque.lista.fim, deque.lista.tamanho)
