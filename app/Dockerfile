FROM python:3.9-slim

# Define o diretório de trabalho
WORKDIR /app

# Instala as dependências
COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt

# Copia o código da aplicação
COPY . .

# Comando para iniciar o servidor
CMD ["python", "app.py"]