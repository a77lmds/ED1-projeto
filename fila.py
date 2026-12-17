from lista_dupla import ListaDupla


class Fila:
    def __init__(self):
        self.lista = ListaDupla()

    def enfileirar_0049(self, valor):
        self.lista.inserir_fim_0049(valor)

    def desenfileirar_0049(self):
        return self.lista.remover_inicio_0049()

    def frente_0049(self):
        if self.lista.inicio is None:
            return None

        return self.lista.inicio.valor

    def vazia_0049(self):
        return self.lista.tamanho == 0

if __name__ == "__main__":

    fila = Fila()

    fila.enfileirar_0049(10)
    fila.enfileirar_0049(20)

    print(fila.frente_0049())          # esperado: 10

    print(fila.desenfileirar_0049())   # esperado: 10
    print(fila.desenfileirar_0049())   # esperado: 20

    print(fila.vazia_0049())           # esperado: True