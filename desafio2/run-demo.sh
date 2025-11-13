#!/bin/bash
set -e # Aborta o script se houver erro

# --- Variáveis ---
VOLUME_NOME="pg-data-desafio"
CONTAINER_NOME="meu-postgres"
DB_PASS="super_senha_segura"

echo "============================================="
echo "INICIANDO DESAFIO 2: PERSISTENCIA DE VOLUMES"
echo "============================================="
echo ""

# --- PASSO 1: Criar o Volume ---
echo "PASSO 1: Criando o volume Docker '$VOLUME_NOME'..."
docker volume create $VOLUME_NOME
echo "Volume criado com sucesso."
echo ""
docker volume ls | grep $VOLUME_NOME
echo ""
sleep 2

# --- PASSO 2: Iniciar a 1ª Instância do Postgres ---
echo "PASSO 2: Iniciando container '$CONTAINER_NOME' (Instancia 1)..."
echo "Montando volume '$VOLUME_NOME' em /var/lib/postgresql/data"
docker run -d --name $CONTAINER_NOME \
    -e POSTGRES_PASSWORD=$DB_PASS \
    -v $VOLUME_NOME:/var/lib/postgresql/data \
    postgres:15-alpine

echo "Aguardando 10s para o Postgres iniciar pela primeira vez..."
sleep 10

# --- PASSO 3: Adicionar Dados ---
echo "PASSO 3: Conectando ao banco e inserindo dados..."
docker exec -i $CONTAINER_NOME psql -U postgres <<EOF
CREATE TABLE IF NOT EXISTS tarefas (
    id SERIAL PRIMARY KEY,
    descricao TEXT NOT NULL
);
INSERT INTO tarefas (descricao) VALUES ('Fazer o Desafio 2');
INSERT INTO tarefas (descricao) VALUES ('Comprar pao');
EOF
echo "Dados inseridos."
echo ""
sleep 2

# --- PASSO 4: Verificar os Dados ---
echo "PASSO 4: Verificando dados na Instancia 1..."
docker exec $CONTAINER_NOME psql -U postgres -c "SELECT * FROM tarefas;"
echo ""
sleep 3

# --- PASSO 5: Remover o Container (O Ponto Crítico!) ---
echo "PASSO 5: Parando e REMOVENDO o container '$CONTAINER_NOME'..."
docker stop $CONTAINER_NOME
docker rm $CONTAINER_NOME
echo "Container removido. Apenas o volume '$VOLUME_NOME' sobrou."
echo ""
docker ps -a | grep $CONTAINER_NOME || echo "Container '$CONTAINER_NOME' nao existe mais (como esperado)."
echo ""
sleep 3

echo "PASSO 6: Iniciando um NOVO container (Instancia 2) usando o MESMO volume..."
docker run -d --name ${CONTAINER_NOME}-instancia2 \
    -e POSTGRES_PASSWORD=$DB_PASS \
    -v $VOLUME_NOME:/var/lib/postgresql/data \
    postgres:15-alpine

echo "Aguardando 5s para o Postgres (Instancia 2) iniciar..."
sleep 5

echo "PASSO 7: Verificando se os dados persistiram na Instancia 2..."
docker exec ${CONTAINER_NOME}-instancia2 psql -U postgres -c "SELECT * FROM tarefas;"
echo ""

echo "============================================="
echo "DESAFIO 2 CONCLUIDO COM SUCESSO!"
echo "Os dados persistiram apos a remocao do container."
echo "Para limpar, execute ./cleanup.sh"
echo "============================================="