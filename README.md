# Food Delivery Web Application (Django Full-Stack)

## Project Description
Food — bu Django asosida yaratilgan full-stack web ilova bo‘lib, foydalanuvchilarga ovqatlarni ko‘rish, savatga qo‘shish va buyurtma berish imkonini beradi. Loyiha REST API va Django template frontend kombinatsiyasida ishlab chiqilgan.

Ushbu loyiha backend arxitektura, autentifikatsiya, savat (cart), buyurtma jarayoni va admin panelni o‘z ichiga oladi.

---

## Main Features

### User Features
- Ro‘yxatdan o‘tish va tizimga kirish
- Ovqatlar katalogini ko‘rish
- Kategoriyalar bo‘yicha filtrlash
- Mahsulotni savatga qo‘shish
- Savatni boshqarish (qo‘shish, kamaytirish, o‘chirish)
- Buyurtma berish (Checkout)
- Buyurtmalar tarixini ko‘rish

### Admin Features
- Ovqatlar va kategoriyalarni boshqarish (CRUD)
- Buyurtmalarni ko‘rish va statusini o‘zgartirish
- Foydalanuvchilarni boshqarish
- Django Admin panel orqali to‘liq nazorat

---

## Tech Stack

### Backend
- Python
- Django
- Django REST Framework
- PostgreSQL
- JWT Authentication

### Frontend
- Django Templates
- HTML / CSS / JavaScript
- Bootstrap yoki Tailwind CSS

### DevOps (Optional)
- Docker
- Gunicorn
- Nginx

---

## Project Structure

food_project/
│
├── users/ # authentication va user management
├── products/ # ovqatlar va kategoriyalar
├── cart/ # savat logikasi
├── orders/ # buyurtmalar tizimi
├── api/ # REST API endpointlar
├── templates/ # frontend sahifalar
├── static/ # css, js, images
└── config/ # asosiy project settings


---

## Installation Guide

### 1. Repository ni clone qilish
```bash
git clone https://github.com/username/food-project.git
cd food-project

2. Virtual environment yaratish
python -m venv venv
source venv/bin/activate     # Linux/Mac
venv\Scripts\activate        # Windows

3. Dependencies o‘rnatish
pip install -r requirements.txt

4. Environment variables yaratish
Loyihaning root papkasida .env fayl yarating:

SECRET_KEY=your_secret_key
DEBUG=True

DB_NAME=food_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432

5. Migratsiyalarni bajarish
python manage.py makemigrations
python manage.py migrate

6. Superuser yaratish
python manage.py createsuperuser

7. Serverni ishga tushirish
python manage.py runserver

Server: http://127.0.0.1:8000
Admin panel: http://127.0.0.1:8000/admin/

API Endpoints (Example)
Method	Endpoint	Description
GET	/api/products/	Barcha mahsulotlar
GET	/api/categories/	Kategoriyalar
POST	/api/cart/add/	Savatga qo‘shish
POST	/api/orders/	Buyurtma yaratish
POST	/api/token/	JWT login
Database Models Overview
User

username

email

password

Category

name

description

Product

name

price

description

image

category

Cart

user

items

Order

user

total_price

status

created_at

Future Improvements

Online to‘lov integratsiyasi

Real-time order tracking

Email va SMS notification

Mobile responsive UI yaxshilash

Caching va performance optimizatsiya
