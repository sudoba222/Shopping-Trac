# Product Management System 🛍️

A full-stack product inventory management application built with **FastAPI** (backend) and **React** (frontend), using **PostgreSQL** as the database.

## 📋 Project Overview

This project is a CRUD (Create, Read, Update, Delete) application for managing product inventory. It demonstrates a complete full-stack architecture with:
- RESTful API backend
- Database integration with SQLAlchemy ORM
- React frontend for user interface
- CORS-enabled communication between frontend and backend

## 🏗️ Architecture

### Backend (FastAPI)
- **Framework**: FastAPI (Python)
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Validation**: Pydantic models

### Frontend (React)
- **Framework**: React 18.2.0
- **HTTP Client**: Axios
- **Development Server**: React Scripts

## 📁 Project Structure

## 🔧 Backend Components

### 1. **database.py**
Handles database connection setup:
- Connects to PostgreSQL database
- Creates SQLAlchemy engine
- Configures session maker for database transactions

### 2. **database_models.py**
Defines SQLAlchemy ORM models:
- `Product` table schema with fields: id, name, description, price, quantity

### 3. **models.py**
Pydantic models for request/response validation:
- `Product` model for API data validation and serialization

### 4. **main.py**
The core FastAPI application with:
- CORS middleware for frontend communication
- Database initialization with seed data
- Complete CRUD API endpoints

## 🚀 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Welcome message |
| `GET` | `/products` | Retrieve all products |
| `GET` | `/products/{id}` | Retrieve a specific product by ID |
| `POST` | `/products` | Create a new product |
| `PUT` | `/products/{id}` | Update an existing product |
| `DELETE` | `/products/{id}` | Delete a product |

## 🗄️ Database Schema

**Product Table:**
- `id` (Integer, Primary Key)
- `name` (String)
- `description` (String)
- `price` (Float)
- `quantity` (Integer)

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.11+
- Node.js and npm
- PostgreSQL database

### Backend Setup

1. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # or
   venv\Scripts\activate  # On Windows
   ```

2. **Install Python dependencies:**
   ```bash
   pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic
   ```

3. **Configure database:**
   Update the database URL in `database.py` with your PostgreSQL credentials:
   ```python
   db_url='postgresql://username:password@localhost:5432/your_database'
   ```

4. **Run the backend:**
   ```bash
   uvicorn main:app --reload
   ```
   Backend will run on `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm start
   ```
   Frontend will run on `http://localhost:3000`

## 🎯 Features Implemented

✅ **Database Integration**: PostgreSQL with SQLAlchemy ORM  
✅ **Auto-initialization**: Seeds database with default products on first run  
✅ **Full CRUD Operations**: Create, Read, Update, Delete products  
✅ **Data Validation**: Pydantic models ensure data integrity  
✅ **CORS Enabled**: Frontend-backend communication configured  
✅ **RESTful API**: Clean and structured API endpoints  
✅ **Dependency Injection**: Database session management with FastAPI dependencies  

## 🔍 Key Implementation Details

- **Database Session Management**: Uses dependency injection pattern for safe database operations
- **Seed Data**: Automatically populates database with sample products if empty
- **CORS Configuration**: Allows requests from `http://localhost:3000`
- **Error Handling**: Returns appropriate messages for not found resources

## 🛠️ Technologies Used

**Backend:**
- FastAPI
- SQLAlchemy
- Pydantic
- PostgreSQL
- Uvicorn

**Frontend:**
- React 18
- Axios
- React Scripts

## 📝 Notes

- The application uses a PostgreSQL database named `sudoba`
- Default products are seeded on initialization
- API runs on port 8000, frontend on port 3000
- CORS is configured to allow communication between ports

## 🚦 Testing the API

You can test the API using:
- **Browser**: Navigate to `http://localhost:8000/docs` for interactive Swagger UI
- **Postman**: Import endpoints and test CRUD operations
- **curl**: Command-line testing

Example:
```bash
# Get all products
curl http://localhost:8000/products

# Get product by ID
curl http://localhost:8000/products/1
```