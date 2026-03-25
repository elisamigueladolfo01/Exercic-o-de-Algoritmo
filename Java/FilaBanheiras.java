import java.util.LinkedList;
import java.util.Queue;

/**
 * Fila de banheiras como TAD
 * Contexto: banheiras aguardando armazenamento ou entrega (primeira chega, primeira sai)
 * Operações:
 * - enqueue (add): adicionar banheira no final da fila
 * - dequeue (poll): remover banheira do início da fila
 * - front (peek): consultar banheira do início da fila
 * - isEmpty: verificar se a fila está vazia
 */
public class FilaBanheiras {

    public static void main(String[] args) {

        Queue<String> fila = new LinkedList<>();

        // Adicionando banheiras à fila
        fila.add("Banheira-01");
        fila.add("Banheira-02");
        fila.add("Banheira-03");

        // Consultar o primeiro da fila
        System.out.println("Primeira banheira da fila: " + fila.peek());

        // Remover banheira da fila
        System.out.println("Banheira removida: " + fila.poll());

        // Verificação se a fila está vazia
        System.out.println(fila.isEmpty() ? "Fila vazia!" : "Ainda há banheiras na fila");

        // Estado atual da fila
        System.out.println("Estado atual da fila: " + fila);
    }
}