from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey
)
from sqlalchemy.orm import (
    sessionmaker,
    declarative_base,
    Session
)
from pydantic import BaseModel
from datetime import datetime

from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()



# This is for models;

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=False)


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    price = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=False)
    categories = Column(String, nullable=False)


class Cart(Base):
    __tablename__ = "cart"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    quantity = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(String, default="pending")
    total_amount = Column(String, default="0")
    created_at = Column(DateTime, default=datetime.utcnow)


Base.metadata.create_all(bind=engine)


# This is for req model;

class SignupRequest(BaseModel):
    username: str
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str


class BookCreate(BaseModel):
    title: str
    author: str
    price: str
    categories: str


class CartCreate(BaseModel):
    user_id: int
    book_id: int
    quantity: int = 1


class OrderCreate(BaseModel):
    user_id: int
    status: str
    total_amount: str



def hash_password(password):
    return password


def verify_password(password, hashed_password):
    return password == hashed_password


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


#api

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/")
def home():
    return {"message": "Powell's Book Store API is running"}



@app.post("/signup")
def signup(user: SignupRequest, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        return {
            "success": False,
            "message": "Email already exists"
        }

    new_user = User(
        username=user.username,
        email=user.email,
        password_hash=hash_password(user.password),
        created_at=datetime.utcnow()
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "success": True,
        "user_id": new_user.id
    }


@app.post("/login")
def login(user: LoginRequest, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not db_user:
        return {
            "success": False,
            "message": "User not found"
        }

    if not verify_password(
        user.password,
        db_user.password_hash
    ):
        return {
            "success": False,
            "message": "Wrong password"
        }

    return {
        "success": True,
        "user_id": db_user.id,
        "username": db_user.username
    }


@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        return {
            "success": False,
            "message": "User not found"
        }

    return {
        "success": True,
        "id": user.id,
        "username": user.username,
        "email": user.email
    }



@app.get("/books")
def get_books(db: Session = Depends(get_db)):
    return db.query(Book).all()


@app.get("/books/{book_id}")
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(
        Book.id == book_id
    ).first()

    if not book:
        return {
            "success": False,
            "message": "Book not found"
        }

    return book


@app.get("/books/category/{category}")
def get_books_by_category(category: str, db: Session = Depends(get_db)):
    return db.query(Book).filter(
        Book.categories == category
    ).all()

@app.post("/books")
def create_book(
    book: BookCreate,
    db: Session = Depends(get_db)
):
    new_book = Book(
        title=book.title,
        author=book.author,
        price=book.price,
        categories=book.categories,
        created_at=datetime.utcnow()
    )

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book



@app.post("/cart")
def add_to_cart(
    item: CartCreate,
    db: Session = Depends(get_db)
):
    new_item = Cart(
        user_id=item.user_id,
        book_id=item.book_id,
        quantity=item.quantity
    )

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return {
        "success": True,
        "cart_id": new_item.id
    }


@app.get("/cart/{user_id}")
def get_cart(user_id: int, db: Session = Depends(get_db)):
    items = db.query(Cart).filter(
        Cart.user_id == user_id
    ).all()

    result = []

    for item in items:
        book = db.query(Book).filter(
            Book.id == item.book_id
        ).first()

        if book:
            result.append({
                "cart_id": item.id,
                "book_id": book.id,
                "title": book.title,
                "author": book.author,
                "price": book.price,
                "quantity": item.quantity,
                "category": book.categories
            })

    return result


@app.get("/cart-count/{user_id}")
def cart_count(
    user_id: int,
    db: Session = Depends(get_db)
):
    count = db.query(Cart).filter(
        Cart.user_id == user_id
    ).count()

    return {"count": count}


@app.delete("/cart/{cart_id}")
def delete_cart_item(
    cart_id: int,
    db: Session = Depends(get_db)
):
    item = db.query(Cart).filter(
        Cart.id == cart_id
    ).first()

    if not item:
        return {
            "success": False,
            "message": "Item not found"
        }

    db.delete(item)
    db.commit()

    return {
        "success": True,
        "message": "Item removed"
    }




@app.post("/orders")
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db)
):
    new_order = Order(
        user_id=order.user_id,
        status=order.status,
        total_amount=order.total_amount
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return {
        "success": True,
        "order_id": new_order.id
    }


@app.get("/orders")
def get_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()
#uvicorn app.main:app --reload
@app.get("/orders/{user_id}")
def get_user_orders(
    user_id: int,
    db: Session = Depends(get_db)
):

    orders = db.query(Order).filter(
        Order.user_id == user_id
    ).all()

    result = []

    for order in orders:
        result.append({
            "id": order.id,
            "status": order.status,
            "total_amount": order.total_amount,
            "created_at": order.created_at
        })

    return result
@app.post("/checkout/{user_id}")
def checkout(
    user_id: int,
    db: Session = Depends(get_db)
):

    cart_items = db.query(Cart).filter(
        Cart.user_id == user_id
    ).all()

    if not cart_items:
        return {
            "success": False,
            "message": "Cart is empty"
        }

    total = 0

    for item in cart_items:

        book = db.query(Book).filter(
            Book.id == item.book_id
        ).first()

        if book:
            total += float(book.price) * item.quantity

    new_order = Order(
        user_id=user_id,
        status="pending",
        total_amount=str(round(total, 2))
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    for item in cart_items:
        db.delete(item)

    db.commit()

    return {
        "success": True,
        "order_id": new_order.id,
        "total_amount": total
    }
@app.post("/checkout/{user_id}")
def checkout(
    user_id: int,
    db: Session = Depends(get_db)
):

    cart_items = db.query(Cart).filter(
        Cart.user_id == user_id
    ).all()

    if not cart_items:
        return {
            "success": False,
            "message": "Cart is empty"
        }

    total = 0

    for item in cart_items:

        book = db.query(Book).filter(
            Book.id == item.book_id
        ).first()

        if book:
            total += float(book.price) * item.quantity

    new_order = Order(
        user_id=user_id,
        status="pending",
        total_amount=str(round(total, 2))
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    for item in cart_items:
        db.delete(item)

    db.commit()

    return {
        "success": True,
        "order_id": new_order.id,
        "total_amount": total
    }
#uvicorn app.main:app --reload
