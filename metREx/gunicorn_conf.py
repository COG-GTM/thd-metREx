import os

from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env'))

host = os.getenv('CF_INSTANCE_INTERNAL_IP', os.getenv('IP_ADDRESS', '127.0.0.1'))
port = os.getenv('PORT', '5000')

bind = ['[{}]:{}'.format(host, port) if ':' in host else '{}:{}'.format(host, port)]

# A single worker keeps one in-process scheduler and one job metric store
workers = 1
threads = int(os.getenv('THREADS', '8'))

# Startup loads jobs from external sources before the worker can heartbeat
timeout = int(os.getenv('GUNICORN_TIMEOUT', '120'))
