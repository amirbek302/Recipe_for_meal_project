# 🍽️ Recipe for Meal — REST API

A recipe management REST API built with **Python, Django REST Framework and PostgreSQL**. The project allows users to register, authenticate, create recipes, upload images and manage their own content.

## 🚀 Features

- **JWT Authentication** — Access and Refresh tokens using Simple JWT.
- **User Registration** — Create a new user account.
- **Recipe Management** — Create, retrieve, update and delete recipes.
- **Image Upload** — Upload recipe images using Django `ImageField`.
- **Permissions System**:
  - Unauthenticated users can view recipes.
  - Authenticated users can create recipes.
  - Only the recipe author or an administrator can update and delete recipes.
- **Automatic Author Assignment** — The authenticated user is automatically assigned as the recipe author.

## 🛠️ Technologies

- Python
- Django
- Django REST Framework
- PostgreSQL
- Simple JWT
- Pillow
- Postman

## 📂 Project Structure

```text
Recipe_for_meal/
│
├── Recipe_for_meal/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── recipes/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── permissions.py
│   └── ...
│
├── media/
│   └── recipes/
│
├── manage.py
└── requirements.txt
```

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
cd Recipe_for_meal
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the virtual environment**

Windows:

```bash
.venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Configure environment variables**

Create a `.env` file and configure your database and Django settings.

Example:

```env
SECRET_KEY=your_secret_key
DB_NAME=your_database
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=127.0.0.1
DB_PORT=5432
```

**6. Apply migrations**

```bash
python manage.py makemigrations
python manage.py migrate
```

**7. Run the development server**

```bash
python manage.py runserver
```

The API will be available at:

```text
http://127.0.0.1:8000/
```

## 🔐 Authentication

The project uses JWT authentication through `djangorestframework-simplejwt`.

- **Access Token** — Used to access protected endpoints.
- **Refresh Token** — Used to obtain a new Access Token.

Send the Access Token in the request headers:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## 📡 API

The recipe endpoint supports retrieving and creating recipes:

```http
GET  /api/v1/recipe/get/
POST /api/v2/recipe/post/
```

For POST requests with an image, use `multipart/form-data`.

Example recipe data:

| Field | Description |
|---|---|
| title | Recipe name |
| description | Recipe description |
| ingredients | List of ingredients |
| cooking_time | Cooking time in minutes |
| image | Recipe image |
| user | Automatically assigned author |

## 🖼️ Media Files

Recipe images are uploaded and stored in:

```text
media/recipes/
```

Django uses `ImageField` to handle uploaded images.

## 🧪 Testing

API requests can be tested using **Postman**.

The project supports testing:
- User registration and authentication.
- JWT token generation and refresh.
- Recipe creation.
- Recipe retrieval.
- Recipe updates and deletion.
- Image uploads.
- Permission restrictions.

## 👨‍💻 Author

Developed as a learning project to practice Django REST Framework, REST API development, JWT authentication, database relationships and permissions.

---

**Project Status:** Completed ✅
