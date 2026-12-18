from lista_dupla import ListaDupla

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
    print(lista2.inicio.valor, lista2.fim.valor, lista2.tamanho) 

    # Testando a remoção do início da lista
    lista3 = ListaDupla()
    lista3.inserir_inicio_0049(10)
    lista3.inserir_inicio_0049(20)
    print(lista3.remover_inicio_0049()) 
    print(lista3.inicio.valor, lista3.fim.valor, lista3.tamanho) 
    print(lista3.remover_inicio_0049()) 
    print(lista3.inicio, lista3.fim, lista3.tamanho) 

    # Testando a remoção do fim da lista
    lista4 = ListaDupla()
    lista4.inserir_fim_0049(10)
    lista4.inserir_fim_0049(20)
    print(lista4.remover_fim_0049())  
    print(lista4.inicio.valor, lista4.fim.valor, lista4.tamanho) 
    print(lista4.remover_fim_0049())  
    print(lista4.inicio, lista4.fim, lista4.tamanho) 


    # Testando buscar um valor na lista
    lista5 = ListaDupla()
    lista5.inserir_fim_0049(10)
    lista5.inserir_fim_0049(20)
    no = lista5.buscar_0049(20)
    print(no.valor if no else None)  
    print(lista5.buscar_0049(99))  
    print(ListaDupla().buscar_0049(10))  

    # Testando a remoção de um valor específico
    lista6 = ListaDupla()
    lista6.inserir_fim_0049(10)
    lista6.inserir_fim_0049(20)
    lista6.inserir_fim_0049(30)
    # Removendo o elemento do meio
    print(lista6.remover_valor_0049(20))  
    # Conferindo os elementos restantes
    print(lista6.inicio.valor, lista6.fim.valor, lista6.tamanho) 
    # Removendo o elemento do início
    print(lista6.remover_valor_0049(10))  
    print(lista6.inicio.valor, lista6.fim.valor, lista6.tamanho) 
    # Removendo o elemento do fim
    print(lista6.remover_valor_0049(30))  
    print(lista6.inicio, lista6.fim, lista6.tamanho) 
    # Tentando remover um valor inexistente
    print(lista6.remover_valor_0049(99))  

    # Testando a liberação da lista
    lista7 = ListaDupla()
    lista7.inserir_fim_0049(10)
    lista7.inserir_fim_0049(20)
    lista7.inserir_fim_0049(30)
    lista7.liberar_0049()
    print(lista7.inicio, lista7.fim, lista7.tamanho) 
    # Testando com a lista vazia
    ListaDupla().liberar_0049()