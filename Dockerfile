# Python rasmiy image
FROM python:3.11-slim

# Ishchi katalog
WORKDIR /app

# Environment o'zgaruvchilari
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Requirements faylini nusxalash va pip o'rnatish
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# Loyiha fayllarini konteynerga nusxalash
COPY . /app/

# Portni ochish
EXPOSE 8000

# Serverni ishga tushurish
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
