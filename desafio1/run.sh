set -e 

REDE_NOME="minha-rede-desafio"
SERVER_IMG="server-web-img"
SERVER_CONT="server-web"
CLIENT_IMG="client-curl-img"
CLIENT_CONT="client-curl"

echo "=== PASSO 1: Criando a rede Docker '$REDE_NOME' ==="
docker network create $REDE_NOME || true

echo "=== PASSO 2: Construindo imagem do servidor ($SERVER_IMG) ==="
docker build -t $SERVER_IMG ./server-web

echo "=== PASSO 3: Construindo imagem do cliente ($CLIENT_IMG) ==="
docker build -t $CLIENT_IMG ./client-curl

echo "=== PASSO 4: Iniciando container do servidor ($SERVER_CONT) ==="
docker run -d \
    --name $SERVER_CONT \
    --network $REDE_NOME \
    $SERVER_IMG

echo "=== PASSO 5: Iniciando container do cliente ($CLIENT_CONT) ==="
docker run -d \
    --name $CLIENT_CONT \
    --network $REDE_NOME \
    $CLIENT_IMG

echo "=== SUCESSO! ==="
echo "Ambiente iniciado."
echo "Para ver a comunicacao, execute: ./logs.sh"
echo "Para limpar o ambiente, execute: ./cleanup.sh"