echo "Parando e removendo containers..."
docker stop server-web client-curl || true
docker rm server-web client-curl || true

echo "Removendo a rede..."
docker network rm minha-rede-desafio || true

echo "Limpeza concluida!"