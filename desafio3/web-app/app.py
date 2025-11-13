import os
import time
from flask import Flask
import redis
import psycopg2
from psycopg2 import OperationalError

app = Flask(__name__)

# --- Configuração ---
# Os nomes 'meu-db' e 'meu-cache' são os nomes dos serviços
# definidos no docker-compose.yml, que funcionam como DNS.
REDIS_HOST = os.environ.get('REDIS_HOST', 'localhost')
DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_USER = os.environ.get('DB_USER', 'postgres')
DB_PASS = os.environ.get('DB_PASSWORD', 'minha_senha_segura')
DB_NAME = os.environ.get('DB_NAME', 'meu_banco')


def get_redis_connection():
    print("Tentando conectar ao Redis...")
    try:
        # Tenta conectar
        cache = redis.Redis(host=REDIS_HOST, port=6379, socket_connect_timeout=3)
        cache.ping()
        print("Conectado ao Redis com sucesso!")
        return cache
    except Exception as e:
        print(f"Nao foi possivel conectar ao Redis: {e}")
        return None

def get_db_connection():
    print("Tentando conectar ao Postgres...")
    retries = 5
    while retries > 0:
        try:
            conn = psycopg2.connect(
                host=DB_HOST,
                user=DB_USER,
                password=DB_PASS,
                dbname=DB_NAME
            )
            print("Conectado ao Postgres com sucesso!")
            return conn
        except OperationalError as e:
            retries -= 1
            print(f"Erro ao conectar ao DB, tentando novamente... ({retries} tentativas restantes)")
            print(f"Erro: {e}")
            time.sleep(5) 
    
    print("Nao foi possivel conectar ao DB apos varias tentativas.")
    return None

db_conn = get_db_connection()
cache = get_redis_connection()


@app.route('/')
def hello():
    global db_conn, cache
    
    cache_msg = ""
    db_msg = ""

    try:
        if cache:
            count = cache.incr('hits')
            cache_msg = f"Este site foi visitado {count} vezes (contagem do Redis)."
        else:
            cache_msg = "Status: Conexao com o Redis falhou. Tentando reconectar..."
            cache = get_redis_connection()
    except Exception as e:
        cache_msg = f"Status: Erro ao comunicar com o Redis: {e}"
        cache = get_redis_connection()

    try:
        if db_conn:
            cur = db_conn.cursor()
            cur.execute('SELECT version();')
            db_version = cur.fetchone()[0]
            cur.close()
            db_msg = f"Status: Conectado! Versao: {db_version}"
        else:
            db_msg = "Status: Conexao com o Postgres falhou. Tentando reconectar..."
            db_conn = get_db_connection()
    except Exception as e:
        db_msg = f"Status: Erro ao comunicar com o DB: {e}"
        db_conn = get_db_connection()

    return f"""
    <h1>Desafio 3 - Docker Compose Orquestrando Serviços</h1>
    <p><b>Serviço 'web' (Python/Flask)</b></p>
    <hr>
    <h2>Comunicacao com o Cache (Redis)</h2>
    <p>{cache_msg}</p>
    <hr>
    <h2>Comunicacao com o Banco (Postgres)</h2>
    <p>{db_msg}</p>
    """

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)