# Desafio 1: Comunicação de Containers em Rede Docker

Este projeto implementa uma solução para o Desafio 1, criando dois containers Docker que se comunicam através de uma rede customizada.

* **Container 1 (Servidor):** `server-web`
    * Imagem: Nginx (baseado em Alpine).
    * Função: Serve uma página `index.html` simples.
    * Rede: Conectado à `minha-rede-desafio`.
    * Porta: configurado para escutar na porta `8080` (interna do container).

* **Container 2 (Cliente):** `client-curl`
    * Imagem: Alpine com cURL.
    * Função: Envia requisições HTTP (`curl`) para o `server-web` a cada 5 segundos.
    * Rede: Conectado à `minha-rede-desafio`.

## 🚀 Como Funciona a Comunicação

A comunicação é possível graças ao **DNS interno do Docker**.

1.  Criamos uma rede customizada (`minha-rede-desafio`).
2.  Quando os containers são anexados a esta rede com nomes (`--name server-web`), o Docker automaticamente permite que eles se encontrem usando esses nomes como hostnames.
3.  Por isso, o script `entrypoint.sh` do cliente pode simplesmente fazer `curl http://server-web:8080`. O Docker resolve `server-web` para o endereço IP interno correto do container do Nginx.

## 🛠️ Como Executar

**Pré-requisitos:** Docker e Docker Compose (ou apenas Docker) instalados.

1.  **Clone o repositório** (ou crie os arquivos conforme a estrutura acima).

2.  **Torne os scripts executáveis** (apenas na primeira vez):
    ```bash
    chmod +x run.sh logs.sh cleanup.sh
    ```

3.  **Construa e Inicie o Ambiente:**
    ```bash
    ./run.sh
    ```
    Este script irá:
    * Criar a rede `minha-rede-desafio`.
    * Construir as imagens `server-web-img` e `client-curl-img`.
    * Iniciar os containers `server-web` e `client-curl` em modo detached (`-d`).

4.  **Verifique a Comunicação:**
    Para ver o cliente fazendo as requisições, execute:
    ```bash
    ./logs.sh
    ```
    (Pressione `Ctrl+C` para parar de ver os logs).

    Para ver o servidor recebendo as requisições (em outro terminal):
    ```bash
    docker logs -f server-web
    ```

5.  **Limpe o Ambiente:**
    Para parar e remover os containers e a rede, execute:
    ```bash
    ./cleanup.sh
    ```