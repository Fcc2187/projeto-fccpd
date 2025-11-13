# Desafio 4: Microsserviços Independentes

Este projeto implementa dois microsserviços que se comunicam via HTTP, conforme os requisitos do desafio.

## 🏛️ Arquitetura

A solução é composta por dois serviços independentes, cada um com seu próprio `Dockerfile` e executando em seu próprio container.

* **`servico-a` (Provedor de Usuários):**
    * Um servidor Flask simples que expõe dados estáticos de usuários.
    * Ele não é exposto publicamente ao computador host. Ele "vive" apenas dentro da rede Docker.

* **`servico-b` (Processador de Usuários):**
    * Um servidor Flask que expõe dados processados.
    * Ele é exposto ao host na porta `5002` para que possamos testá-lo.
    * Quando seu endpoint é chamado, ele atua como um **cliente HTTP** e faz uma requisição para o `servico-a`.

## 🔗 Endpoints e Comunicação

A comunicação é orquestrada pelo Docker Compose, que cria uma rede interna (`minha-rede-microsservicos`).

1.  **`servico-a` (Container `servico_a`, Porta Interna `5001`)**
    * `GET /users`: Retorna a lista completa de usuários em JSON.
        *Exemplo de Resposta:* `[{"id": 1, "nome": "Alice", ...}, ...]`

2.  **`servico-b` (Container `servico_b`, Porta Exposta `5002`)**
    * `GET /processed-users`:
        1.  Faz uma requisição `GET` interna para `http://servico-a:5001/users`. O Docker Compose resolve o nome `servico-a` para o IP interno correto do container.
        2.  Recebe o JSON.
        3.  Processa os dados para um formato mais amigável.
        4.  Retorna o novo JSON.

## 🏃 Como Executar

**Pré-requisitos:** Docker e Docker Compose (vem com o Docker Desktop).

1.  **Torne o script de limpeza executável** (apenas na primeira vez):
    ```bash
    chmod +x cleanup.sh
    ```

2.  **Inicie a Aplicação (Build e Run):**
    No seu terminal MINGW64, dentro da pasta `desafio4/`, execute:
    ```bash
    docker-compose up --build
    ```
    Você verá os logs de ambos os serviços iniciando.

3.  **Teste a Comunicação (no seu Navegador):**
    Abra o Google Chrome e acesse o **Serviço B**:
    **`http://localhost:5002/processed-users`**

    **Resultado Esperado:**
    Você verá o JSON processado que o Serviço B criou após consultar o Serviço A:
    ```json
    [
      "O usuario Alice (ID: 1) esta ativo desde 2021.",
      "O usuario Bob (ID: 2) esta ativo desde 2022.",
      "O usuario Charlie (ID: 3) esta ativo desde 2020."
    ]
    ```
    *No terminal do `docker-compose`, você verá os logs do `servico_a` confirmando que ele foi consultado.*

4.  **Pare e Limpe o Ambiente:**
    * No terminal onde o `docker-compose up` está rodando, pressione **`Ctrl + C`**.
    * Execute o script de limpeza:
    ```bash
    ./cleanup.sh
    ```