from playwright.sync_api import sync_playwright
import os, time

os.makedirs("static/screenshots", exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 800})

    # ── 1. HOME with chatbot open ──────────────────────────────────────────────
    page.goto("http://localhost:8000/")
    page.wait_for_timeout(2000)
    page.evaluate("toggleChat()")          # open chatbot
    page.wait_for_timeout(800)
    page.screenshot(path="static/screenshots/chatbot_open.png", full_page=False)

    # ── 2. Chatbot with a reply ────────────────────────────────────────────────
    page.fill("#chatInput", "What products do you have?")
    page.click(".chat-send")
    page.wait_for_timeout(8000)            # wait for AI reply
    page.screenshot(path="static/screenshots/chatbot_reply.png", full_page=False)

    # ── 3. Home page (full) ────────────────────────────────────────────────────
    page.evaluate("toggleChat()")          # close chatbot
    page.wait_for_timeout(400)
    page.screenshot(path="static/screenshots/home.png", full_page=True)

    # ── 4. Products page ───────────────────────────────────────────────────────
    page.goto("http://localhost:8000/products")
    page.wait_for_timeout(2000)
    page.screenshot(path="static/screenshots/products.png", full_page=True)

    # ── 5. Electronics category ────────────────────────────────────────────────
    page.goto("http://localhost:8000/products?category=electronics")
    page.wait_for_timeout(2000)
    page.screenshot(path="static/screenshots/electronics.png", full_page=True)

    # ── 6. Product detail ──────────────────────────────────────────────────────
    page.goto("http://localhost:8000/product/1")
    page.wait_for_timeout(2000)
    page.screenshot(path="static/screenshots/product_detail.png", full_page=False)

    # ── 7. Checkout ────────────────────────────────────────────────────────────
    page.goto("http://localhost:8000/checkout")
    page.wait_for_timeout(1500)
    page.screenshot(path="static/screenshots/checkout.png", full_page=False)

    # ── 8. Admin login ─────────────────────────────────────────────────────────
    page.goto("http://localhost:8000/admin")
    page.wait_for_timeout(1000)
    page.screenshot(path="static/screenshots/admin_login.png", full_page=False)

    # ── 9. Admin dashboard ─────────────────────────────────────────────────────
    page.fill('input[name="username"]', "admin")
    page.fill('input[name="password"]', "aicarthub2024")
    page.click('button[type="submit"]')
    page.wait_for_timeout(1500)
    page.screenshot(path="static/screenshots/admin_dashboard.png", full_page=False)

    # ── 10. Admin orders ───────────────────────────────────────────────────────
    page.goto("http://localhost:8000/admin/orders")
    page.wait_for_timeout(1000)
    page.screenshot(path="static/screenshots/admin_orders.png", full_page=False)

    # ── 11. Admin products ─────────────────────────────────────────────────────
    page.goto("http://localhost:8000/admin/products")
    page.wait_for_timeout(1000)
    page.screenshot(path="static/screenshots/admin_products.png", full_page=False)

    # ── 12. Admin chat logs ────────────────────────────────────────────────────
    page.goto("http://localhost:8000/admin/chats")
    page.wait_for_timeout(1000)
    page.screenshot(path="static/screenshots/admin_chats.png", full_page=False)

    browser.close()
    print("All screenshots saved!")
