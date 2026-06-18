# 1. Baza: lekki obraz Pythona [cite: 13]
FROM python:3.11-slim

# 2. Katalog roboczy w kontenerze
WORKDIR /app

# 3. Kopiujemy listę bibliotek i instalujemy je
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Kopiujemy resztę plików projektu (app.py, templates, static)
COPY . .

# 5. Informujemy o porcie (standard dla Flask to 5000) [cite: 13]
EXPOSE 5000

# 6. Uruchomienie (Zadanie dodatkowe: używamy gunicorna zamiast python app.py)
# Format: gunicorn -b adres:port nazwa_pliku:nazwa_instancji_flask
CMD gunicorn -b 0.0.0.0:$PORT app:app
