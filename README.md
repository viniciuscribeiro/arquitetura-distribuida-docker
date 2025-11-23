# Arquitetura Distribuída com Balanceamento DNS e Sessão Centralizada

![Status](https://img.shields.io/badge/Status-Concluído-success)
![Docker](https://img.shields.io/badge/Docker-Container-blue)
![Python](https://img.shields.io/badge/Python-Flask-yellow)
![Redis](https://img.shields.io/badge/Redis-Session-red)

Este projeto implementa uma arquitetura de aplicação web de 3 camadas (Apresentação, Lógica, Dados), focada em **escalabilidade horizontal** e **alta disponibilidade**. 

O sistema utiliza **Round Robin DNS** para distribuir tráfego entre múltiplos servidores de aplicação e resolve o desafio de persistência de estado utilizando **Redis** para sessões compartilhadas.

---

## 🏗️ Arquitetura da Rede

A infraestrutura é composta por **5 servidores distintos** rodando em containers Docker na rede `172.20.0.0/16`:

| Servidor | IP | Função | Tecnologia |
|---|---|---|---|
| **DNS Server** | `172.20.0.2` | Balanceamento de Carga (Round Robin) | BIND9 |
| **Web Server 01** | `172.20.0.10` | Aplicação Web (Frontend + Backend) | Python (Flask) |
| **Web Server 02** | `172.20.0.11` | Aplicação Web (Frontend + Backend) | Python (Flask) |
| **Web Server 03** | `172.20.0.12` | Aplicação Web (Frontend + Backend) | Python (Flask) |
| **Database** | `172.20.0.3` | Persistência de Dados (Usuários) | PostgreSQL |
| **Session Store** | `172.20.0.4` | Persistência de Sessão Centralizada | Redis |

### Diagrama da Solução
<img width="2613" height="1622" alt="mapa_rede" src="https://github.com/user-attachments/assets/8ec949b1-4796-4a17-b70b-58818a452151" />

---

## 🚀 Funcionalidades e Diferenciais

* **Balanceamento de Carga via DNS:** O servidor BIND9 distribui as requisições entre os 3 servidores web de forma cíclica.
* **Sessão Distribuída (Redis):** O usuário pode fazer login no *Servidor 01* e ser redirecionado para o *Servidor 02* sem perder a sessão. O estado é mantido externamente no Redis.
* **Tolerância a Falhas:** Se um servidor web cair, o sistema continua operando e a sessão do usuário é preservada nos servidores restantes.
* **Identificação Dinâmica:** A interface exibe em tempo real qual servidor (`hostname`) está processando a requisição.

---

## 🛠️ Tecnologias Utilizadas

* **Docker & Docker Compose:** Orquestração dos containers e rede virtual.
* **Python (Flask):** Framework web para o backend.
* **Flask-Session:** Gerenciamento de sessões server-side.
* **PostgreSQL:** Banco de dados relacional.
* **Redis:** Banco de dados em memória (NoSQL) para sessões.
* **BIND9:** Servidor DNS para configuração de Zonas e Round Robin.

---

## ⚙️ Como Executar o Projeto

### Pré-requisitos
* Docker Desktop instalado e rodando.

### Passo a Passo

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/SEU-USUARIO/NOME-DO-REPO.git](https://github.com/SEU-USUARIO/NOME-DO-REPO.git)
    cd NOME-DO-REPO
    ```

2.  **Inicie a infraestrutura:**
    ```bash
    docker-compose up --build
    ```

3.  **Configuração de DNS (Importante):**
    Para que o navegador acesse via domínio localmente, adicione a seguinte entrada no seu arquivo `hosts`:
    * **Windows:** `C:\Windows\System32\drivers\etc\hosts` (Abrir como Admin)
    * **Linux/Mac:** `/etc/hosts`
    
    Adicione a linha:
    ```text
    127.0.0.2 [www.meutrabalho.com](https://www.meutrabalho.com).br
    ```

4.  **Acesse o sistema:**
    Abra o navegador em: `http://www.meutrabalho.com.br`

### Credenciais de Teste
O sistema cria automaticamente dois usuários ao iniciar:
* **Admin:** Usuário `admin` / Senha `admin`
* **Aluno:** Usuário `aluno` / Senha `1234`

---

## 🧪 Testes Automatizados

O projeto inclui testes unitários para validar o funcionamento das rotas e autenticação. Para rodar:

```bash
docker exec -it servidor_web_01 python tests.py

````

----

## 👨‍💻 Autor

Desenvolvido por **Vinicius Cordeiro Ribeiro** como parte da disciplina Redes de Computadores.

