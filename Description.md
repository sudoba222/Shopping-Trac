# 🛒 Shopping Trac - Product Inventory Management System

> **Track. Manage. Grow.** - Streamline your inventory with smart product management that scales with your business.

## 📖 Table of Contents
- [What Does This Application Do?](#what-does-this-application-do)
- [Core Functionality](#-core-functionality)
- [Project Architecture](#-project-architecture)
- [Project Structure](#-project-structure)
- [Technologies Used](#-technologies-used)
- [Setup & Installation](#️-setup--installation)
- [API Endpoints](#-api-endpoints)
- [Database Schema](#️-database-schema)
- [How It Works](#-how-it-works)
- [Who Is This For?](#-who-is-this-for)
- [Key Benefits](#-key-benefits)
- [Use Case Example](#-use-case-example)

---

## What Does This Application Do?

**Shopping Trac** is a complete inventory management solution that helps businesses track and manage their product catalog in real-time. It's designed to simplify the day-to-day operations of managing stock, prices, and product information.

The system maintains a comprehensive database of products and provides both a powerful backend API and an intuitive frontend interface for managing your inventory efficiently.

---

## 🎯 Core Functionality

### 1. **Product Catalog Management**
The system maintains a comprehensive database of products, storing essential information for each item:
- **Product Name** - What the item is called
- **Description** - Detailed information about the product
- **Price** - Current selling price
- **Quantity** - How many units are in stock

### 2. **Real-Time Inventory Tracking**
Users can instantly view their entire product inventory, allowing them to:
- See all products at a glance
- Check current stock levels
- Monitor pricing across the catalog
- Access detailed product information on demand

### 3. **Add New Products**
When new items arrive or need to be added to the catalog:
- Enter complete product details through a simple interface
- Set initial stock quantities
- Define pricing
- Store product descriptions for customer reference

### 4. **Update Existing Products**
As business needs change, the system allows you to:
- Modify product prices instantly
- Update stock quantities when items are received or sold
- Edit product descriptions and names
- Keep information current and accurate

### 5. **Remove Discontinued Products**
When products are no longer carried:
- Delete items from the catalog
- Clean up the inventory database
- Maintain an accurate, current product list

---

## 🏗️ Project Architecture

### Backend (FastAPI)
- **Framework**: FastAPI (Python)
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Validation**: Pydantic models
- **API Style**: RESTful

### Frontend (React)
- **Framework**: React 18.2.0
- **HTTP Client**: Axios
- **Development Server**: React Scripts
- **Design**: Modern, responsive UI

### Communication
- CORS-enabled for seamless frontend-backend communication
- JSON-based data exchange
- Real-time updates

---

## 📁 Project Structure

### File Descriptions

| File | Purpose |
|------|---------|
| `database.py` | PostgreSQL connection setup and SQLAlchemy engine configuration |
| `database_models.py` | Defines the Product table schema using SQLAlchemy ORM |
| `models.py` | Pydantic models for API request/response validation |
| `main.py` | Core FastAPI app with all CRUD endpoints and business logic |
| `frontend/` | Complete React application for user interface |

---

## 🛠️ Technologies Used

### Backend Stack
- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **Pydantic** - Data validation using Python type annotations
- **PostgreSQL** - Robust relational database
- **Uvicorn** - Lightning-fast ASGI server

### Frontend Stack
- **React 18** - JavaScript library for building user interfaces
- **Axios** - Promise-based HTTP client
- **React Scripts** - Configuration and scripts for Create React App

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.11 or higher
- Node.js 16+ and npm
- PostgreSQL database

### Backend Setup

1. **Clone the repository and navigate to project:**
   ```bash
   cd project1
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   
   # On macOS/Linux:
   source venv/bin/activate
   
   # On Windows:
   venv\Scripts\activate
   ```

3. **Install Python dependencies:**
   ```bash
   pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic
   ```

4. **Configure your database:**
   
   Edit `database.py` and update the connection string:
   ```python
   db_url='postgresql://your_username:your_password@localhost:5432/your_database'
   ```

5. **Run the backend server:**
   ```bash
   uvicorn main:app --reload
   ```
   
   ✅ Backend will be running at `http://localhost:8000`
   
   📚 API Documentation available at `http://localhost:8000/docs`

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
   
   ✅ Frontend will open at `http://localhost:3000`

---

## 🚀 API Endpoints

| Method | Endpoint | Description | Request Body |
|--------|----------|-------------|--------------|
| `GET` | `/` | Welcome message | - |
| `GET` | `/products` | Retrieve all products | - |
| `GET` | `/products/{id}` | Get specific product by ID | - |
| `POST` | `/products` | Create a new product | Product JSON |
| `PUT` | `/products/{id}` | Update existing product | Product JSON |
| `DELETE` | `/products/{id}` | Delete a product | - |

---

## 🗄️ Database Schema

### Product Table

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | Integer | Primary Key, Indexed | Unique product identifier |
| `name` | String | - | Product name |
| `description` | String | - | Product description |
| `price` | Float | - | Product price |
| `quantity` | Integer | - | Stock quantity |

---

## 🔄 How It Works

### System Flow

1. **Application Startup**
   - FastAPI server initializes
   - Connects to PostgreSQL database
   - Creates Product table if it doesn't exist
   - Seeds database with sample products (if empty)
   - Enables CORS for frontend communication

2. **User Interactions**
   - User opens React frontend in browser
   - Frontend loads and displays all products via API call
   - User performs actions (view, add, edit, delete)
   - Frontend sends HTTP requests to backend API
   - Backend processes request and updates database
   - Response sent back to frontend
   - UI updates to reflect changes

3. **Data Persistence**
   - All operations immediately saved to PostgreSQL
   - Database transactions ensure data integrity
   - No data loss on server restart

### Technical Workflow

---

## 💼 Who Is This For?

This application is ideal for:

- 🏪 **Small retail businesses** managing their inventory
- 🛍️ **E-commerce stores** tracking online product catalogs
- 📦 **Warehouse managers** monitoring stock levels
- 🏬 **Shop owners** needing simple inventory control
- 🎓 **Business students** learning full-stack development
- 👨‍💻 **Developers** wanting a production-ready template
- 🚀 **Startups** needing quick inventory solutions

---

## 🌟 Key Benefits

| Benefit | Description |
|---------|-------------|
| ✅ **Centralized Management** | All product information in one place |
| ✅ **Real-Time Updates** | Changes reflect immediately |
| ✅ **Easy to Use** | Intuitive interface requires no training |
| ✅ **Reliable** | Database-backed storage ensures data safety |
| ✅ **Scalable** | Can grow from 10 to 10,000+ products |
| ✅ **Fast** | Quick responses for smooth user experience |
| ✅ **Accessible** | Web-based, access from anywhere |
| ✅ **Modern Stack** | Built with industry-standard technologies |

---

## 📊 Use Case Example

### Scenario: Electronics Shop Owner Daily Operations

**8:00 AM - Morning Check**
- Opens Shopping Trac dashboard
- Reviews inventory levels before opening
- Identifies low-stock items

**11:00 AM - Customer Purchase**
- Customer buys 3 phones
- Updates quantity from 10 to 7 units
- Change saved instantly to database

**2:00 PM - New Stock Arrival**
- Delivery of new laptop models arrives
- Adds new product with:
  - Name: "Gaming Laptop X1"
  - Description: "High-performance gaming laptop"
  - Price: $1,299
  - Quantity: 20 units

**4:00 PM - Promotional Sale**
- Decides to run tablet promotion
- Updates tablet price from $350 to $299
- Change reflects immediately for all users

**6:00 PM - Cleanup**
- Removes discontinued phone models
- Deletes obsolete products from catalog
- Maintains clean, current inventory

**Result**: All operations completed in seconds through intuitive web interface with automatic data persistence!

---

## 🎓 Educational Value

This project serves as an excellent learning resource, demonstrating:

- ✨ Full-stack development with modern technologies
- 🔌 RESTful API design principles
- 💾 Database integration and ORM usage
- 🔄 Frontend-backend communication
- 📝 CRUD operations implementation
- 🏛️ Real-world application architecture
- 🔐 Data validation and error handling
- 🌐 CORS configuration for web applications

---
