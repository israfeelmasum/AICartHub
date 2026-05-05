import utils.clients
import utils.http_session
import utils.transport
import utils.session
import json
import uuid
from datetime import datetime
from typing import Optional
from fastapi import FastAPI, Request, Depends, Form, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database import get_db, Product, Order, ChatLog, init_db
from seed_data import seed
from chatbot import get_ai_response, clear_history

app = FastAPI(title="AICartHub", description="Global E-Commerce Platform for Small Businesses")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "aicarthub2024"


@app.on_event("startup")
async def startup():
    seed()


# ─── PUBLIC ROUTES ────────────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
async def home(request: Request, db: Session = Depends(get_db)):
    products = db.query(Product).filter(Product.is_active == True).all()
    categories = {}
    for p in products:
        categories.setdefault(p.category, []).append(p)
    return templates.TemplateResponse("index.html", {
        "request": request,
        "categories": categories,
        "all_products": products,
    })


@app.get("/products", response_class=HTMLResponse)
async def products_page(request: Request, category: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Product).filter(Product.is_active == True)
    if category:
        query = query.filter(Product.category == category)
    products = query.all()
    all_cats = [r[0] for r in db.query(Product.category).distinct().all()]
    return templates.TemplateResponse("products.html", {
        "request": request,
        "products": products,
        "category": category,
        "all_categories": all_cats,
    })


@app.get("/product/{product_id}", response_class=HTMLResponse)
async def product_detail(product_id: int, request: Request, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    related = db.query(Product).filter(
        Product.category == product.category,
        Product.id != product_id,
        Product.is_active == True
    ).limit(3).all()
    return templates.TemplateResponse("product_detail.html", {
        "request": request,
        "product": product,
        "related": related,
    })


@app.get("/checkout", response_class=HTMLResponse)
async def checkout_page(request: Request, db: Session = Depends(get_db)):
    products = db.query(Product).filter(Product.is_active == True).all()
    products_map = {p.id: {"name": p.name, "price": p.price, "unit": p.unit, "emoji": p.image_emoji} for p in products}
    return templates.TemplateResponse("checkout.html", {
        "request": request,
        "products_map": json.dumps(products_map),
    })


@app.post("/place-order")
async def place_order(
    request: Request,
    customer_name: str = Form(...),
    customer_phone: str = Form(...),
    customer_email: str = Form(""),
    customer_address: str = Form(...),
    country: str = Form(""),
    items: str = Form(...),
    notes: str = Form(""),
    db: Session = Depends(get_db),
):
    try:
        items_data = json.loads(items)
        total = sum(item["price"] * item["qty"] for item in items_data)
        order_num = f"ORD-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:6].upper()}"
        order = Order(
            order_number=order_num,
            customer_name=customer_name,
            customer_phone=customer_phone,
            customer_email=customer_email,
            customer_address=customer_address,
            country=country,
            items=items,
            total_amount=total,
            notes=notes,
            status="pending",
        )
        db.add(order)
        db.commit()
        db.refresh(order)
        return RedirectResponse(url=f"/order-success/{order.order_number}", status_code=303)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/order-success/{order_number}", response_class=HTMLResponse)
async def order_success(order_number: str, request: Request, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.order_number == order_number).first()
    if not order:
        raise HTTPException(status_code=404)
    items = json.loads(order.items)
    return templates.TemplateResponse("order_success.html", {
        "request": request,
        "order": order,
        "items": items,
    })


# ─── CHATBOT API ──────────────────────────────────────────────────────────────

class ChatRequest(BaseModel):
    message: str
    session_id: str


class ClearRequest(BaseModel):
    session_id: str


@app.post("/api/chat")
async def chat(payload: ChatRequest, db: Session = Depends(get_db)):
    response = await get_ai_response(payload.session_id, payload.message)
    log = ChatLog(session_id=payload.session_id, user_message=payload.message, bot_response=response)
    db.add(log)
    db.commit()
    return {"response": response}


@app.post("/api/chat/clear")
async def clear_chat(payload: ClearRequest):
    clear_history(payload.session_id)
    return {"status": "cleared"}


# ─── PRODUCTS API ─────────────────────────────────────────────────────────────

@app.get("/api/products")
async def api_products(category: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Product).filter(Product.is_active == True)
    if category:
        query = query.filter(Product.category == category)
    products = query.all()
    return [{"id": p.id, "name": p.name, "price": p.price,
             "unit": p.unit, "category": p.category, "emoji": p.image_emoji,
             "description": p.description} for p in products]


# ─── ADMIN ROUTES ─────────────────────────────────────────────────────────────

def check_admin(request: Request):
    token = request.cookies.get("admin_token")
    return token == f"{ADMIN_USERNAME}:{ADMIN_PASSWORD}"


@app.get("/admin", response_class=HTMLResponse)
async def admin_login_page(request: Request):
    if check_admin(request):
        return RedirectResponse(url="/admin/dashboard")
    return templates.TemplateResponse("admin/login.html", {"request": request, "error": None})


@app.post("/admin/login")
async def admin_login(request: Request, username: str = Form(...), password: str = Form(...)):
    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        response = RedirectResponse(url="/admin/dashboard", status_code=303)
        response.set_cookie("admin_token", f"{username}:{password}", httponly=True)
        return response
    return templates.TemplateResponse("admin/login.html", {"request": request, "error": "Incorrect username or password."})


@app.get("/admin/logout")
async def admin_logout():
    response = RedirectResponse(url="/admin")
    response.delete_cookie("admin_token")
    return response


@app.get("/admin/dashboard", response_class=HTMLResponse)
async def admin_dashboard(request: Request, db: Session = Depends(get_db)):
    if not check_admin(request):
        return RedirectResponse(url="/admin")
    total_orders = db.query(Order).count()
    pending_orders = db.query(Order).filter(Order.status == "pending").count()
    confirmed_orders = db.query(Order).filter(Order.status == "confirmed").count()
    revenue = sum(o.total_amount or 0 for o in db.query(Order).filter(Order.status != "cancelled").all())
    recent_orders = db.query(Order).order_by(Order.created_at.desc()).limit(10).all()
    total_products = db.query(Product).filter(Product.is_active == True).count()
    chat_count = db.query(ChatLog).count()
    return templates.TemplateResponse("admin/dashboard.html", {
        "request": request,
        "total_orders": total_orders,
        "pending_orders": pending_orders,
        "confirmed_orders": confirmed_orders,
        "revenue": revenue,
        "recent_orders": recent_orders,
        "total_products": total_products,
        "chat_count": chat_count,
    })


@app.get("/admin/orders", response_class=HTMLResponse)
async def admin_orders(request: Request, status: Optional[str] = None, db: Session = Depends(get_db)):
    if not check_admin(request):
        return RedirectResponse(url="/admin")
    query = db.query(Order)
    if status:
        query = query.filter(Order.status == status)
    orders = query.order_by(Order.created_at.desc()).all()
    for o in orders:
        o.items_parsed = json.loads(o.items) if o.items else []
    return templates.TemplateResponse("admin/orders.html", {
        "request": request,
        "orders": orders,
        "current_status": status,
    })


@app.post("/admin/orders/{order_id}/status")
async def update_order_status(order_id: int, request: Request, status: str = Form(...), db: Session = Depends(get_db)):
    if not check_admin(request):
        raise HTTPException(status_code=403)
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404)
    order.status = status
    order.updated_at = datetime.utcnow()
    db.commit()
    return RedirectResponse(url="/admin/orders", status_code=303)


@app.get("/admin/products", response_class=HTMLResponse)
async def admin_products(request: Request, db: Session = Depends(get_db)):
    if not check_admin(request):
        return RedirectResponse(url="/admin")
    products = db.query(Product).all()
    return templates.TemplateResponse("admin/products.html", {"request": request, "products": products})


@app.post("/admin/products/{product_id}/stock")
async def update_stock(product_id: int, request: Request, stock: float = Form(...), price: float = Form(...), db: Session = Depends(get_db)):
    if not check_admin(request):
        raise HTTPException(status_code=403)
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404)
    product.stock = stock
    product.price = price
    db.commit()
    return RedirectResponse(url="/admin/products", status_code=303)


@app.get("/admin/chats", response_class=HTMLResponse)
async def admin_chats(request: Request, db: Session = Depends(get_db)):
    if not check_admin(request):
        return RedirectResponse(url="/admin")
    chats = db.query(ChatLog).order_by(ChatLog.created_at.desc()).limit(100).all()
    return templates.TemplateResponse("admin/chats.html", {"request": request, "chats": chats})


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
