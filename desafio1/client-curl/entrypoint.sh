#!/bin/sh

# O nome 'server-web' será resolvido pelo DNS interno do Docker,
# pois ambos os containers estarão na mesma rede 'minha-rede'.

echo "Iniciando cliente cURL..."
echo "Tentando acessar http://server-web:8080"

while true
do
    echo "----------------------------------------"
    echo "TIME: $(date)"
    echo "Enviando requisicao para 'server-web':"
    
    # 1. Executa o cURL
    curl http://server-web:8080
    
    echo "\nRequisicao enviada. Aguardando 5 segundos..."
    echo "----------------------------------------"
    
    # 2. Espera 5 segundos antes da próxima requisição
    sleep 5
done