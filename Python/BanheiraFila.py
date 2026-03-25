from collections import deque

class FilaBanheiras:
    
    # Fila de Banheiras como TAD
    # Contexto: banheiras aguardando armazenamento ou entrega (primeira chega, primeira sai)
    
    def __init__(self):
        # Inicializa uma fila vazia
        self.itens = deque()

    def enqueue(self, banheira):
        # Adiciona uma banheira ao final da fila
        self.itens.append(banheira)

    def dequeue(self):
        # Remove e retorna a banheira do início da fila
        if not self.is_empty():
            return self.itens.popleft()
        else:
            print("Fila vazia! Nenhuma banheira para remover.")
            return None

    def front(self):
        # Consulta a banheira do início sem remover
        if not self.is_empty():
            return self.itens[0]
        else:
            print("Fila vazia! Nenhuma banheira no início.")
            return None

    def is_empty(self):
        # Verifica se a fila está vazia
        return len(self.itens) == 0


if __name__ == "__main__":
    fila = FilaBanheiras()
    fila.enqueue("Banheira-01")
    fila.enqueue("Banheira-02")
    fila.enqueue("Banheira-03")

    print("Primeira da fila:", fila.front())
    print("Banheira removida:", fila.dequeue())
    print("Fila vazia?", fila.is_empty())
    print("Estado atual da fila:", list(fila.itens))