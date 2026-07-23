# 📚 Powell's Book Store — Backend

Backend API for an online bookstore built with **FastAPI**, **SQLAlchemy**, and **PostgreSQL**.

This backend provides APIs for user authentication, book management, shopping cart operations, order management, and checkout.

---

## 🚀 Features

* 👤 User registration and login
* 🔐 Password verification
* 📖 Get all books
* 🔎 Get a single book by ID
* 🏷️ Filter books by category
* ➕ Add new books
* 🛒 Add books to shopping cart
* 🛍️ Get user's shopping cart
* 🔢 Get cart item count
* ❌ Remove items from cart
* 📦 Create orders
* 📋 Get all orders
* 👤 Get orders for a specific user
* 💳 Checkout and automatically create an order
* 🗄️ PostgreSQL database integration
* 🌐 CORS support

---

## 🛠️ Tech Stack

* **Python**
* **FastAPI**
* **SQLAlchemy**
* **Pydantic**
* **PostgreSQL**
* **Uvicorn**
* **python-dotenv**

---

## 📂 Database Models

The application currently includes the following database models:

### User

Stores user account information.

* `id`
* `username`
* `email`
* `password_hash`
* `created_at`

### Book

Stores information about books available in the store.

* `id`
* `title`
* `author`
* `price`
* `created_at`
* `categories`

### Cart

Stores items added to a user's shopping cart.

* `id`
* `user_id`
* `book_id`
* `quantity`
* `created_at`

### Order

Stores customer orders.

* `id`
* `user_id`
* `status`
* `total_amount`
* `created_at`

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd <PROJECT_FOLDER>
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic python-dotenv
```

---

## 🔐 Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=your_database_connection_string
```

The application loads the database URL from the environment using `python-dotenv`.

> ⚠️ Never commit your `.env` file or database credentials to GitHub.

Add the following to `.gitignore`:

```gitignore
.env
venv/
__pycache__/
```

---

## ▶️ Running the Application

Start the FastAPI server with:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

---

## 📖 API Documentation

FastAPI automatically provides interactive API documentation.

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

You can use these pages to test the API endpoints directly from your browser.

---

# 🔑 API Endpoints

## Authentication

### Register

```http
POST /signup
```

Creates a new user account.

Example request:

```json
{
  "username": "john",
  "email": "john@example.com",
  "password": "123456"
}
```

---

### Login

```http
POST /login
```

Authenticates an existing user.

Example request:

```json
{
  "email": "john@example.com",
  "password": "123456"
}
```

---

## 👤 Users

### Get User

```http
GET /users/{user_id}
```

Returns information about a specific user.

---

## 📚 Books

### Get All Books

```http
GET /books
```

Returns all available books.

### Get Book

```http
GET /books/{book_id}
```

Returns a specific book by ID.

### Get Books by Category

```http
GET /books/category/{category}
```

Returns books that belong to a specific category.

### Create Book

```http
POST /books
```

Creates a new book.

Example request:

```json
{
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "price": "30",
  "categories": "Programming"
}
```

---

## 🛒 Shopping Cart

### Add to Cart

```http
POST /cart
```

Adds a book to a user's shopping cart.

Example request:

```json
{
  "user_id": 1,
  "book_id": 2,
  "quantity": 1
}
```

### Get User Cart

```http
GET /cart/{user_id}
```

Returns all items in a user's shopping cart.

### Get Cart Count

```http
GET /cart-count/{user_id}
```

Returns the number of items in the user's cart.

### Remove Cart Item

```http
DELETE /cart/{cart_id}
```

Removes an item from the shopping cart.

---

## 📦 Orders

### Create Order

```http
POST /orders
```

Creates a new order.

Example request:

```json
{
  "user_id": 1,
  "status": "pending",
  "total_amount": "50"
}
```

### Get All Orders

```http
GET /orders
```

Returns all orders.

### Get User Orders

```http
GET /orders/{user_id}
```

Returns all orders belonging to a specific user.

---

## 💳 Checkout

```http
POST /checkout/{user_id}
```

The checkout process:

1. Gets all items in the user's cart.
2. Checks whether the cart is empty.
3. Calculates the total price.
4. Creates a new order.
5. Sets the order status to `pending`.
6. Deletes the user's cart items.
7. Returns the created order ID and total amount.

Example response:

```json
{
  "success": true,
  "order_id": 10,
  "total_amount": 75.5
}
```

---

## 🗃️ Project Structure

A recommended project structure:

```text
project/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🔒 Security Notes

The project currently includes basic password handling and verification.

For production use, it is strongly recommended to:

* Use a secure password hashing algorithm such as `bcrypt` or `Argon2`.
* Implement JWT-based authentication.
* Protect private endpoints with authentication.
* Validate user permissions before accessing user-specific data.
* Restrict CORS origins instead of allowing all origins.
* Store sensitive configuration only in environment variables.
* Use HTTPS in production.

---

## 🚧 Future Improvements

Possible improvements for future versions:

* [ ] JWT Authentication
* [ ] Secure password hashing with bcrypt or Argon2
* [ ] User authorization and roles
* [ ] Admin dashboard
* [ ] Book update and delete endpoints
* [ ] Cart quantity update endpoint
* [ ] Order status management
* [ ] Payment gateway integration
* [ ] Book search functionality
* [ ] Pagination for books and orders
* [ ] Database migrations with Alembic
* [ ] Automated tests with Pytest
* [ ] Docker support
* [ ] Production deployment

---

## 📄 License

This project is for educational and development purposes.
