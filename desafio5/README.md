# Desafio 5: Arquitetura com API Gateway

Este projeto implementa uma arquitetura de microsserviços com um API Gateway centralizando o acesso. O Gateway atua como o **Ponto Único de Entrada (Single Point of Entry)** para o cliente, escondendo a complexidade da rede de microsserviços.

## 🏛️ Arquitetura

A solução é composta por 3 serviços orquestrados pelo Docker Compose:

1.  **`gateway` (Nginx):**
    * Este é o **Ponto Único de Entrada**. Ele é o único container que expõe uma porta (`80`) para o computador host (seu PC).
    * Ele usa `nginx.conf` para atuar como um **Proxy Reverso**.
    * Ele não contém lógica de negócio; sua única função é **rotear** requisições.

2.  **`servico-a` (Flask/Python):**
    * Microsserviço que fornece dados de usuários.
    * Roda na porta interna `5001`.
    * **Não** é acessível de fora, apenas de dentro da rede Docker (pelo Gateway).

3.  **`servico-b` (Flask/Python):**
    * Microsserviço que fornece dados de pedidos.
    * Roda na porta interna `5002`.
    * **Não** é acessível de fora.

## 🔗 Fluxo da Requisição

O cliente (você, seu navegador, etc.) **só fala com o Gateway na porta 80**.

1.  **Requisição do Cliente:** `GET http://localhost/users`
2.  **Gateway (Nginx)**: Recebe a requisição.
3.  **Gateway (Nginx)**: Vê que o caminho (`location`) é `/users`.
4.  **Gateway (Nginx)**: Consulta sua regra (`nginx.conf`) e repassa (`proxy_pass`) a requisição para `http://servico-a:5001/users`. O Docker Compose resolve o nome `servico-a` para o IP interno correto.
5.  **Serviço A**: Recebe a requisição, processa e retorna o JSON dos usuários.
6.  **Gateway (Nginx)**: Recebe a resposta do Serviço A e a devolve para o Cliente.

O mesmo fluxo ocorre para `http://localhost/orders`, mas o Gateway roteia para `http://servico-b:5002/orders`.

O cliente nunca sabe que `servico-a` ou `servico-b` existem.

## 🏃 Como Executar e Testar

**Pré-requisitos:** Docker e Docker Compose (vem com o Docker Desktop).

1.  **Torne o script de limpeza executável** (apenas na primeira vez):
    ```bash
    chmod +x cleanup.sh
    ```

2.  **Inicie a Aplicação (Build e Run):**
    No seu terminal MINGW64, dentro da pasta `desafio5/`, execute:
    ```bash
    docker-compose up --build
    ```
    Você verá os logs dos 3 serviços iniciando.

3.  **Teste o Gateway (em um NOVO terminal):**
    Use `curl` (ou seu navegador) para fazer requisições para `localhost` na **porta 80** (a porta padrão, então não precisa nem digitá-la).

    * **Teste 1: Ver o Gateway**
        ```bash
        curl http://localhost/
        ```
        *Resultado:* `API Gateway (Nginx) - Desafio 5...`

    * **Teste 2: Ver os Usuários (via Gateway)**
        ```bash
        curl http://localhost/users
        ```
        *Resultado:* `[{"id":1,"nome":"Alice"},{"id":2,"nome":"Bob"}]`

    * **Teste 3: Ver os Pedidos (via Gateway)**
        ```bash
        curl http://localhost/orders
        ```
        *Resultado:* `[{"id":101,"item":"Laptop","usuario_id":1}, ...]`

    *Enquanto você faz os testes, observe o terminal do `docker-compose` e veja os logs do `gateway`, `servico_a` e `servico_b` aparecendo!*

4.  **Pare e Limpe o Ambiente:**
    * No terminal onde o `docker-compose up` está rodando, pressione **`Ctrl + C`**.
    * Execute o script de limpeza:
    ```bash
    ./cleanup.sh
    ```