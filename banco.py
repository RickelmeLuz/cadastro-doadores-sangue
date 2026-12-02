import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def obter_conexao():
    ssl_habilitado = os.getenv('DB_SSL', 'false').strip().lower() in ('1', 'true', 'yes', 'on')
    config = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': int(os.getenv('DB_PORT', '3306')),
        'user': os.getenv('DB_USER'),
        'password': os.getenv('DB_PASSWORD'),
        'database': os.getenv('DB_NAME'),
    }
    if ssl_habilitado:
        config['ssl_disabled'] = False
    return mysql.connector.connect(**config)