# AutoRIA Clone (Django Project)

A full-stack web application built with Django — a clone of the AUTO.RIA platform for buying and selling cars.

---

## Features

* User authentication (register, login, profile)
* Car listings with advanced filters (brand, model, price, year, etc.)
* Favorites system (like cars)
* Admin panel for managing:

  * Cars
  * Brands
  * Models
  * Cities & regions
  * Users
* Image upload via Cloudinary
* AJAX “load more” pagination
* Search system
* Responsive UI

---

## Tech Stack

* Python 3.10+
* Django 6+
* PostgreSQL (Supabase or any DB)
* JavaScript (Vanilla JS)
* HTML / CSS
* Cloudinary (image storage)

---

## Installation

### 1. Clone repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### 2. Create virtual environment

```bash
python -m venv venv
```

Activate:

```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the root directory:

```env
# Django
SECRET_KEY=your_secret_key
DEBUG=True

# Database
DB_NAME=your_db_name
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=your_db_host
DB_PORT=5432

# Email (SMTP)
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password

# Cloudinary
CLOUD_NAME=your_cloud_name
CLOUD_API_KEY=your_api_key
CLOUD_API_SECRET=your_api_secret

# Web3 (optional)
INFURA_URL=your_infura_url
RECEIVER_WALLET=your_wallet_address

# Google OAuth
GOOGLE_CLIENT_ID=your_client_id
GOOGLE_CLIENT_SECRET=your_client_secret
GOOGLE_REDIRECT_URI=your_redirect_uri
```

---

## Database Setup

### Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Create superuser

```bash
python manage.py createsuperuser
```

---

## Run Project

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

---

## Security Notice

Never commit your `.env` file or any real credentials to version control.
All sensitive data must be stored in environment variables.

---

## Notes

* This project is for educational/portfolio purposes.
* Make sure `DEBUG=False` in production.
* Always rotate exposed API keys.
