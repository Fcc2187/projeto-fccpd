# 🚀 Projeto: Desafios Docker - Fundamentos e Arquitetura

Este repositório contém as soluções para uma série de 5 desafios práticos de Docker e arquitetura de sistemas. Cada desafio está contido em seu próprio diretório, com todos os arquivos, scripts e explicações necessárias para executá-lo de forma independente.

## 📁 Estrutura do Projeto

* `/desafio1` - **Redes e Comunicação Básica:** Demonstra como dois containers se comunicam em uma rede Docker customizada.
* `/desafio2` - **Volumes e Persistência:** Mostra como persistir dados de um banco de dados (PostgreSQL) usando volumes Docker, mesmo após o container ser destruído.
* `/desafio3` - **Docker Compose e Multi-Serviço:** Orquestra um stack de 3 serviços (Web, DB, Cache) usando `docker-compose.yml`.
* `/desafio4` - **Microsserviços Independentes:** Implementa a comunicação HTTP direta entre dois microsserviços distintos.
* `/desafio5` - **API Gateway:** Centraliza o acesso a múltiplos microsserviços usando um API Gateway (Nginx) como Ponto Único de Entrada.

## 🛠️ Pré-requisitos

Antes de começar, garanta que você tenha:

1.  **Docker Desktop** instalado e em execução.
2.  Um terminal **MINGW64 (Git Bash)** ou similar para executar os scripts `.sh`.

## 🚀 Como Executar os Desafios

Todas as instruções detalhadas, arquivos de código e `README.md` específicos estão **localizados dentro da pasta de cada desafio**.

Para executar um desafio:

1.  Navegue até o diretório do desafio desejado (ex: `cd desafio1`).
2.  Leia o `README.md` dentro daquela pasta para instruções de execução e explicações da arquitetura.
3.  Siga os passos indicados, que geralmente envolvem executar scripts como `./run.sh` ou `docker-compose up`.
