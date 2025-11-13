# Desafio 3: Docker Compose Orquestrando Serviços

Este projeto demonstra como usar o `docker-compose.yml` para definir, iniciar e gerenciar uma aplicação multi-serviço (multi-container).

## 🏛️ Arquitetura

A aplicação é composta por 3 serviços, todos executando em containers separados, mas conectados pela mesma rede Docker (`minha-rede-app`):

* **`web` (Serviço Customizado):**
    * Uma aplicação Python/Flask que atua como frontend.
    * Ela é construída a partir do `Dockerfile` na pasta `web-app/`.
    * É o único serviço acessível do exterior (pelo navegador), na porta `5000`.

* **`db` (Serviço de Banco de Dados):**
    * Utiliza a imagem oficial `postgres:15-alpine`.
    * Armazena seus dados em um **Volume Docker** (`meu-db-data`) para garantir persistência.
    * Não é acessível de fora, apenas pela aplicação `web`.

* **`cache` (Serviço de Cache):**
    * Utiliza a imagem oficial `redis:7-alpine`.
    * Usado pela aplicação `web` para manter um contador de visitas.
    * Também não é acessível de fora.

## 🔗 Comunicação e Dependências

A mágica do Docker Compose acontece aqui:

1.  **Rede (`minha-rede-app`):** Ao criar uma rede customizada, o Docker ativa um DNS interno. Isso permite que o container `web` encontre o container `db` simplesmente chamando pelo seu nome de serviço: `meu-db`. (O mesmo vale para `meu-cache`).

2.  **Variáveis de Ambiente:** O `docker-compose.yml` injeta as variáveis de ambiente (como `DB_HOST=meu-db`) no container `web`. O `app.py` então lê essas variáveis para saber onde encontrar o banco e o cache.

3.  **`depends_on`:** A seção `depends_on` no serviço `web` garante que o Docker Compose iniciará os containers `db` e `cache` *antes* de iniciar o container `web`.
    * **Nota Importante:** `depends_on` **não** espera o *aplicativo* (Postgres, Redis) estar pronto, apenas o *container*. Por isso, no `app.py`, adicionamos um loop de "retries" (tentativas) para lidar com o tempo que o Postgres leva para inicializar.

## 🏃 Como Executar

**Pré-requisitos:** Docker e Docker Compose (vem com o Docker Desktop).

1.  **Torne o script de limpeza executável** (apenas na primeira vez):
    ```bash
    chmod +x cleanup.sh
    ```

2.  **Inicie a Aplicação (Build e Run):**
    No seu terminal MINGW64, dentro da pasta `desafio3/`, execute:
    ```bash
    docker-compose up --build
    ```
    * `docker-compose up`: Inicia tudo o que está definido no arquivo.
    * `--build`: Força o Docker a construir a imagem do `web-app` (importante se você alterar o `app.py`).

    Você verá os logs dos 3 serviços entrelaçados no seu terminal.

3.  **Teste no Navegador:**
    Abra o Google Chrome e acesse:
    **`http://localhost:5000`**

    Você verá a mensagem de boas-vindas e o status de conexão com o Redis (contador de visitas) e com o Postgres (versão do banco). Recarregue a página para ver o contador do Redis aumentar!

4.  **Pare e Limpe o Ambiente:**
    * No terminal onde o `docker-compose up` está rodando, pressione **`Ctrl + C`**.
    * Execute o script de limpeza para remover tudo (containers, rede e o volume de dados):
    ```bash
    ./cleanup.sh
    ```