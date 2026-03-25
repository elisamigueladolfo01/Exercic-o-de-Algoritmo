import java.util.Stack;

/**
 * Pilha de banheiras como TAD
 * Contexto: banheiras empilhadas para armazenamento (última colocada sai primeiro)
 * Operações:
 * - push: adicionar banheira
 * - pop: remover banheira do topo
 * - peek: consultar banheira do topo
 * - isEmpty: verificar se a pilha está vazia
 */
public class PilhaBanheiras {

    public static void main(String[] args) {

        Stack<String> pilha = new Stack<>();

        // Inserindo banheiras na pilha
        pilha.push("Banheira-01");
        pilha.push("Banheira-02");
        pilha.push("Banheira-03");

        // Consultar topo
        System.out.println("Topo da pilha: " + pilha.peek());

        // Remover banheira do topo
        System.out.println("Banheira removida: " + pilha.pop());

        // Verificação se está vazia
        System.out.println(pilha.isEmpty() ? "Pilha vazia!" : "Ainda há banheiras na pilha");

        // Estado atual da pilha
        System.out.println("Estado atual da pilha: " + pilha);
    }
}