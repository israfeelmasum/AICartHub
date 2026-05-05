# AICartHub 🛒

**AICartHub** is a full-stack e-commerce platform for small businesses — sell any product to anyone, anywhere in the world. Features a customer storefront, an AI-powered chatbot for 24/7 customer support (runs fully local — no cloud costs), and a complete admin panel for managing orders and inventory.

> Built with **FastAPI** · **SQLite** · **Jinja2** · **Ollama (local AI)** · No cloud AI fees

---

## Screenshots

### 🤖 AI Chatbot

| Chatbot Open | Chatbot Reply |
|---|---|
| ![Chatbot Open](static/screenshots/chatbot_open.png) | ![Chatbot Reply](static/screenshots/chatbot_reply.png) |

### 🛒 Store

| Home Page | All Products |
|---|---|
| ![Home](static/screenshots/home.png) | ![Products](static/screenshots/products.png) |

| Electronics Category | Product Detail |
|---|---|
| ![Electronics](static/screenshots/electronics.png) | ![Product Detail](static/screenshots/product_detail.png) |

| Checkout | |
|---|---|
| ![Checkout](static/screenshots/checkout.png) | |

### ⚙️ Admin Panel

| Admin Login | Admin Dashboard |
|---|---|
| ![Admin Login](static/screenshots/admin_login.png) | ![Admin Dashboard](static/screenshots/admin_dashboard.png) |

| Orders Management | Products Management |
|---|---|
| ![Admin Orders](static/screenshots/admin_orders.png) | ![Admin Products](static/screenshots/admin_products.png) |

| AI Chat Logs | |
|---|---|
| ![Admin Chats](static/screenshots/admin_chats.png) | |

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Running the App](#running-the-app)
- [Admin Panel](#admin-panel)
- [AI Chatbot](#ai-chatbot)
- [API Reference](#api-reference)
- [Database Schema](#database-schema)
- [Configuration](#configuration)
- [Contributing](#contributing)
- [License](#license)

---

## Features

### Customer-Facing
- Browse products by category (Electronics, Clothing, Home & Garden, and more)
- Product detail pages with full descriptions and images
- Client-side shopping cart (localStorage) with real-time item count
- Checkout form with global country support and order confirmation
- Unique order number per purchase (`ORD-YYYYMMDD-XXXXXX`)
- Works for any product type — clothing, electronics, food, crafts, and more

### AI Chatbot (100% Local — No Cloud Costs)
- Embedded **ShopBot** chat widget powered by **Ollama** running on your own machine
- Knows your full product catalog automatically
- No API fees — runs entirely on your own hardware
- Quick-reply buttons for common customer questions
- Per-session conversation history with rolling 20-message window
- All chat logs visible in the admin panel

### Admin Panel
- Secure cookie-based login
- Dashboard with live KPIs: total orders, revenue, product count, chat count
- Order management with full status lifecycle (pending → confirmed → processing → shipped → delivered / cancelled)
- Product inventory management (stock and price editing)
- Chatbot conversation log viewer (last 100 conversations)

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | [FastAPI](https://fastapi.tiangolo.com/) (Python) |
| ASGI Server | [Uvicorn](https://www.uvicorn.org/) |
| Database | SQLite |
| ORM | [SQLAlchemy](https://www.sqlalchemy.org/) |
| Templates | [Jinja2](https://jinja.palletsprojects.com/) |
| Async HTTP | [httpx](https://www.python-httpx.org/) |
| AI / LLM | [Ollama](https://ollama.com/) + any local model (Qwen3, Llama3, Mistral…) |
| Frontend | HTML5, CSS3, Vanilla JavaScript |

---

## Project Structure

```
AICartHub/
├── main.py               # FastAPI app — all routes
├── database.py           # SQLAlchemy models and DB setup
├── chatbot.py            # AI chatbot logic (Ollama integration)
├── seed_data.py          # Initial product seeding script
├── requirements.txt      # Python dependencies
├── aicarthub.db          # SQLite database (auto-created on first run)
├── static/
│   ├── css/
│   │   └── style.css     # All application styles
│   └── screenshots/      # App screenshots
└── templates/
    ├── index.html        # Home page
    ├── products.html     # Product listing
    ├── product_detail.html
    ├── checkout.html
    ├── order_success.html
    └── admin/
        ├── login.html
        ├── dashboard.html
        ├── orders.html
        ├── products.html
        └── chats.html
```

---

## Getting Started

### Prerequisites

- **Python 3.10+**
- **pip**
- **Ollama** — for the AI chatbot ([install guide](https://ollama.com/download))
- Pull a model in Ollama (any of these work):
  ```bash
  ollama pull qwen3:0.6b   # fast lightweight model (recommended)
  ollama pull qwen3        # larger, more capable
  ollama pull llama3.2
  ollama pull mistral
  ```

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/israfeelmasum/AICartHub.git
   cd AICartHub
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Seed the product catalog**
   ```bash
   python seed_data.py
   ```

### Running the App

1. **Start Ollama** (in a separate terminal)
   ```bash
   ollama serve
   ```

2. **Start the app**
   ```bash
   uvicorn main:app --reload
   ```

3. **Open your browser**
   ```
   http://localhost:8000
   ```

The database and tables are created automatically on first run.

---

## Admin Panel

Access at `http://localhost:8000/admin`

| Field | Value |
|---|---|
| Username | `admin` |
| Password | `aicarthub2024` |

**Capabilities:**
- **Dashboard** — live KPIs (orders, revenue, products, chats)
- **Orders** — filter by status, update order lifecycle
- **Products** — edit stock levels and prices
- **Chats** — review last 100 ShopBot conversations

---

## AI Chatbot

**ShopBot** is powered by a locally hosted **Ollama** instance — zero cloud fees, full privacy.

- `POST /api/chat` — send a message, get a reply
- `POST /api/chat/clear` — clear conversation history for a session
- Maintains a rolling window of the last 20 messages per session
- Change the model in `chatbot.py` to any Ollama model you have installed

> The app runs fully without Ollama — chat requests return a graceful error message, all other features work normally.

---

## API Reference

### Public Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/` | Home page |
| `GET` | `/products` | Product listing (optional `?category=` filter) |
| `GET` | `/product/{id}` | Product detail page |
| `GET` | `/checkout` | Shopping cart and checkout |
| `POST` | `/place-order` | Submit an order |
| `GET` | `/order-success/{order_number}` | Order confirmation |
| `GET` | `/api/products` | JSON product list |
| `POST` | `/api/chat` | Send a chatbot message |
| `POST` | `/api/chat/clear` | Clear chatbot session |

### Admin Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/admin` | Login page |
| `POST` | `/admin/login` | Authenticate |
| `GET` | `/admin/logout` | Log out |
| `GET` | `/admin/dashboard` | KPI overview |
| `GET` | `/admin/orders` | All orders |
| `POST` | `/admin/orders/{id}/status` | Update order status |
| `GET` | `/admin/products` | Product inventory |
| `POST` | `/admin/products/{id}/stock` | Update stock and price |
| `GET` | `/admin/chats` | Last 100 chatbot conversations |

---

## Database Schema

### `products`

| Column | Type | Description |
|---|---|---|
| `id` | Integer PK | Auto-increment |
| `name` | String | Product name |
| `category` | String | Product category |
| `description` | Text | Product description |
| `price` | Float | Price (USD) |
| `unit` | String | `kg`, `piece`, `dozen`, etc. |
| `stock` | Float | Available quantity |
| `image_emoji` | String | Fallback emoji |
| `image_url` | String | Product image URL |
| `is_active` | Boolean | Soft-delete flag |
| `created_at` | DateTime | Record creation time |

### `orders`

| Column | Type | Description |
|---|---|---|
| `id` | Integer PK | |
| `order_number` | String UNIQUE | Format: `ORD-YYYYMMDD-XXXXXX` |
| `customer_name` | String | |
| `customer_phone` | String | |
| `customer_email` | String | |
| `customer_address` | Text | |
| `country` | String | Customer's country |
| `items` | Text | JSON array of ordered items |
| `total_amount` | Float | Order total |
| `status` | String | `pending` / `confirmed` / `processing` / `shipped` / `delivered` / `cancelled` |
| `notes` | Text | Special instructions |
| `created_at` | DateTime | |
| `updated_at` | DateTime | |

### `chatlogs`

| Column | Type | Description |
|---|---|---|
| `id` | Integer PK | |
| `session_id` | String | Unique per browser session |
| `user_message` | Text | Customer message |
| `bot_response` | Text | AI response |
| `created_at` | DateTime | |

---

## Configuration

Change the AI model in `chatbot.py`:

```python
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL      = "qwen3:0.6b"   # swap to any installed Ollama model
```

Change the admin password in `main.py`:

```python
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "your-new-password"
```

> For production, move credentials to environment variables.

---

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit: `git commit -m "Add your feature"`
4. Push: `git push origin feature/your-feature`
5. Open a Pull Request

---

## License

This project is licensed under the [MIT License](LICENSE).

---

<p align="center">
  Built for small businesses worldwide — sell anything, anywhere, with AI support. 🌍
</p>
