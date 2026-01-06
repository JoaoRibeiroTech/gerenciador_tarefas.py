# 📝 Gerenciador de Tarefas (CLI)

Um aplicativo de linha de comando simples e eficiente desenvolvido em Python para organizar suas tarefas diárias. O projeto foca em usabilidade direta e tratamento de erros para garantir uma experiência estável.

---

## 🚀 Funcionalidades

O sistema oferece as seguintes operações básicas de um CRUD (Create, Read, Delete):

* **Adicionar Tarefas:** Permite a inserção de novos itens na lista com um loop de repetição para múltiplas entradas.
* **Visualização Dinâmica:** Lista todas as tarefas salvas com seus respectivos índices numéricos.
* **Remoção Inteligente:** Permite excluir tarefas pelo número. O sistema valida se o número existe e trata erros caso o usuário digite letras.
* **Tratamento de Exceções:** Proteção contra erros de entrada (`ValueError` e `IndexError`), evitando que o programa feche inesperadamente.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python
* **Conceitos:** Funções, Listas, Estruturas de Repetição (While), Condicionais (If/Else) e Tratamento de Erros (Try/Except).

---

## 📦 Como Executar

1.  **Pré-requisitos:** Certifique-se de ter o Python instalado.
2.  **Download:** Salve o arquivo `gerenciador_tarefas.py`.
3.  **Execução:** Abra o terminal na pasta do arquivo e execute:
    ```bash
    python gerenciador_tarefas.py
    ```

---

## 📋 Exemplo de Uso

Ao executar o script, o menu principal será exibido:

1. Adicionar tarefa 
2. Visualizar tarefas 
3. Remover tarefa 
4. Sair
Escolha uma opção:
