class PilhaBanheiras:
    
   #Pilha de Banheiras como TAD
    #Contexto: banheiras empilhadas para armazenamento (última colocada sai primeiro)
    
   
    def __init__(self):
        #Inicializa uma pilha vazia
        self.itens = []

    def push(self, banheira):
        #Adiciona uma banheira ao topo da pilha
        self.itens.append(banheira)

    def pop(self):
        #Remove e retorna a banheira do topo
        if not self.is_empty():
            return self.itens.pop()
        else:
            print("Pilha vazia! Nenhuma banheira para remover.")
            return None

    def peek(self):
        #Consulta a banheira do topo sem remover
        if not self.is_empty():
            return self.itens[-1]
        else:
            print("Pilha vazia! Nenhuma banheira no topo.")
            return None

    def is_empty(self):
        #Verifica se a pilha está vazia
        return len(self.itens) == 0

if __name__ == "__main__":
    pilha = PilhaBanheiras()
    pilha.push("Banheira-01")
    pilha.push("Banheira-02")
    pilha.push("Banheira-03")

    print("Topo da pilha:", pilha.peek())
    print("Banheira removida:", pilha.pop())
    print("Pilha vazia?", pilha.is_empty())
    print("Estado atual da pilha:", pilha.itens)