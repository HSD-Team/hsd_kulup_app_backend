# HSD Kulüp API'nin Docker imajı.
FROM python:3.12-slim

WORKDIR /app

# Önce yalnızca requirements.txt kopyalanır: kod değişince paketler yeniden kurulmaz.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Açılışta önce tablolar kurulur ya da güncellenir, sonra API başlar.
CMD ["sh", "-c", "alembic upgrade head && fastapi run app/main.py --port 8000"]
