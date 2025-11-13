# Desafio 2: Volumes e Persistência de Dados

Este projeto demonstra como os dados de um container podem persistir mesmo após o container ser destruído, usando a funcionalidade de **Volumes** do Docker.

Usamos a imagem oficial do PostgreSQL para simular um banco de dados real.

## 🚀 O Conceito

1.  **Container (Efêmero):** Um container é, por padrão, "efêmero". Se você escrever arquivos dentro dele e o container for removido, esses arquivos são perdidos junto com ele.
2.  **Volume (Persistente):** Um Volume Docker é uma "mochila" de dados gerenciada pelo Docker. Ele existe *fora* do container.
3.  **A Mágica (`-v`):** Ao iniciar um container, usamos a flag `-v nome-do-volume:/caminho/no/container`. Isso diz ao Docker: "Pegue a 'mochila' `nome-do-volume` e a conecte na pasta `/caminho/no/container`".

Neste desafio, conectamos nosso volume (`pg-data-desafio`) na pasta onde o Postgres salva seus dados (`/var/lib/postgresql/data`).

## 🛠️ Como Executar

**Pré-requisitos:** Docker Desktop rodando.

1.  **Torne os scripts executáveis** (apenas na primeira vez):
    ```bash
    chmod +x run-demo.sh cleanup.sh
    ```

2.  **Execute a Demonstração:**
    ```bash
    ./run-demo.sh
    ```
    O script é autoexplicativo. Ele irá:
    * Criar um volume.
    * Iniciar um container (Instancia 1) e adicionar dados ("Fazer o Desafio 2", "Comprar pao").
    * Provar que os dados estão lá.
    * **Destruir** o container.
    * Iniciar um **novo container** (Instancia 2) usando o mesmo volume.
    * Provar que os dados ainda estão lá, confirmando a persistência.

3.  **Limpe o Ambiente:**
    Para remover os containers e o volume de dados, execute:
    ```bash
    ./cleanup.sh
    ```