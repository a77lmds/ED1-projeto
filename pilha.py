from lista_dupla import ListaDupla


class Pilha:
    def __init__(self):
        self.lista = ListaDupla()

    def empilhar_0049(self, valor):
        self.lista.inserir_inicio_0049(valor)

    def desempilhar_0049(self):
        return self.lista.remover_inicio_0049()

    def topo_0049(self):
        if self.lista.inicio is None:
            return None

        return self.lista.inicio.valor

    def vazia_0049(self):
        return self.lista.tamanho == 0

if __name__ == "__main__":

    pilha = Pilha()

    pilha.empilhar_0049(10)
    pilha.empilhar_0049(14)
    
    print(pilha.topo_0049())        
    print(pilha.desempilhar_0049()) 
    print(pilha.desempilhar_0049()) 
    print(pilha.vazia_0049())  
