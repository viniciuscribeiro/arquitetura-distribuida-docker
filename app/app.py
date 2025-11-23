import os
import psycopg2
import redis
from flask import Flask, render_template, request, redirect, session, url_for
from flask_session import Session
from datetime import datetime

app = Flask(__name__)

app.config['SECRET_KEY'] = 'minha_chave_super_secreta_123'

# --- CONFIGURAÇÃO DE SESSÃO CENTRALIZADA (Redis) ---
# Isso garante que a sessão funcione em múltiplos servidores 
app.config['SESSION_TYPE'] = 'redis'
app.config['SESSION_PERMANENT'] = False
app.config['SESSION_USE_SIGNER'] = True
app.config['SESSION_REDIS'] = redis.from_url('redis://servidor_sessao:6379')
Session(app)

# --- CONFIGURAÇÃO DO BANCO DE DADOS (Postgres) ---
def get_db_connection():
    conn = psycopg2.connect(
        host="servidor_dados",
        database="users_db",
        user="admin",
        password="senha_secreta"
    )
    return conn

# --- INICIALIZAÇÃO DO BANCO (Cria tabela e usuários) ---
# Cumpre o requisito de ter usuários pré-cadastrados 
def init_db():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        # Cria tabela se não existir
        cur.execute('CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, username VARCHAR(50), password VARCHAR(50), name VARCHAR(100));')
        
        # Verifica se já tem usuários, se não, cria 2
        cur.execute('SELECT count(*) FROM users;')
        if cur.fetchone()[0] == 0:
            cur.execute("INSERT INTO users (username, password, name) VALUES ('admin', 'admin', 'Administrador do Sistema');")
            cur.execute("INSERT INTO users (username, password, name) VALUES ('aluno', '1234', 'Aluno Engenharia');")
            conn.commit()
            print("--- Usuários de teste criados com sucesso! ---")
        
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Erro ao conectar no DB (pode ser que ele ainda esteja subindo): {e}")

# --- ROTAS DA APLICAÇÃO ---

@app.route('/', methods=['GET', 'POST'])
def login():
    msg = ''
    # Pega o ID do servidor atual (ex: Servidor_01)
    server_id = os.getenv('SERVER_ID', 'Desconhecido')

    if request.method == 'POST' and 'username' in request.form and 'password' in request.form:
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT * FROM users WHERE username = %s AND password = %s', (username, password))
        account = cur.fetchone()
        cur.close()
        conn.close()

        if account:
            # LOGIN COM SUCESSO: Salva dados na sessão (no Redis)
            session['loggedin'] = True
            session['id'] = account[0]
            session['username'] = account[1]
            session['name'] = account[3]
            session['login_time'] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            # Gera um ID de sessão visível para prova 
            session['session_code'] = os.urandom(4).hex().upper()
            return redirect(url_for('perfil'))
        else:
            msg = 'Login ou Senha incorretos!'

    return render_template('login.html', msg=msg, server_id=server_id)

@app.route('/meu-perfil')
def perfil():
    # Verifica se está logado
    if 'loggedin' in session:
        server_id = os.getenv('SERVER_ID', 'Desconhecido')
        return render_template('perfil.html', 
                               name=session['name'], 
                               server_id=server_id,
                               time=session['login_time'],
                               code=session['session_code'])
    return redirect(url_for('login'))

@app.route('/logout')
def logout():
    session.pop('loggedin', None)
    session.pop('id', None)
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    # Tenta iniciar o DB antes de rodar
    init_db()
    # Roda na porta 80 dentro do container
    app.run(host='0.0.0.0', port=80)