echo "Limpando o ambiente do Desafio 2..."

docker stop meu-postgres meu-postgres-instancia2 &> /dev/null || true
docker rm meu-postgres meu-postgres-instancia2 &> /dev/null || true

echo "Removendo volume 'pg-data-desafio'..."
docker volume rm pg-data-desafio &> /dev/null || true

echo "Ambiente limpo."