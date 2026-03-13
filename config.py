import os

# Si existe la variable DATABASE_URL (en la nube), la usa. 
# Si no, usa los valores por defecto (local).
DB_CONFIG = {
    'host':     os.environ.get('DB_HOST', 'localhost'),
    'user':     os.environ.get('DB_USER', 'root'),
    'password': os.environ.get('DB_PASSWORD', ''),
    'database': os.environ.get('DB_NAME', 'votaciones_app_db'),
    'port':     int(os.environ.get('DB_PORT', )),
    'charset':  'utf8mb4',
    'ssl_disabled': False # Aiven a veces requiere SSL, Flask-MySQL lo maneja
}