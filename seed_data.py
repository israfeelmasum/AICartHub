from database import SessionLocal, Product, init_db

IMG = {
    # Electronics
    "headphones":  "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800&q=85&fit=crop",
    "smartwatch":  "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=800&q=85&fit=crop",
    "powerbank":   "https://images.unsplash.com/photo-1609091839311-d5365f9ff1c5?w=800&q=85&fit=crop",
    # Clothing
    "tshirt":      "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=800&q=85&fit=crop",
    "jacket":      "https://images.unsplash.com/photo-1551537482-f2075a1d41f2?w=800&q=85&fit=crop",
    "sneakers":    "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=800&q=85&fit=crop",
    # Home & Garden
    "candles":     "https://images.unsplash.com/photo-1602607764991-1f1bb3d5c1bb?w=800&q=85&fit=crop",
    "mug":         "https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?w=800&q=85&fit=crop",
    "plant":       "https://images.unsplash.com/photo-1485955900006-10f4d324d411?w=800&q=85&fit=crop",
}

PRODUCTS = [
    # ── Electronics ──────────────────────────────────────────────────────────
    {
        "name": "Wireless Bluetooth Headphones",
        "category": "electronics",
        "description": "Premium over-ear headphones with active noise cancellation, 30-hour battery life, and crystal-clear sound. Compatible with all devices via Bluetooth 5.0 or 3.5mm jack.",
        "price": 49.99,
        "unit": "piece",
        "stock": 80.0,
        "image_emoji": "🎧",
        "image_url": IMG["headphones"],
    },
    {
        "name": "Smart Watch Pro",
        "category": "electronics",
        "description": "Feature-packed smartwatch with heart rate monitor, GPS tracking, sleep analysis, and 7-day battery. Water resistant up to 50m. Works with iOS and Android.",
        "price": 89.99,
        "unit": "piece",
        "stock": 60.0,
        "image_emoji": "⌚",
        "image_url": IMG["smartwatch"],
    },
    {
        "name": "Portable Power Bank 20000mAh",
        "category": "electronics",
        "description": "High-capacity power bank with dual USB-A and USB-C ports. Fast charge 3.0 support. Charges your phone up to 5 times. Compact, lightweight design — perfect for travel.",
        "price": 34.99,
        "unit": "piece",
        "stock": 120.0,
        "image_emoji": "🔋",
        "image_url": IMG["powerbank"],
    },
    # ── Clothing ─────────────────────────────────────────────────────────────
    {
        "name": "Premium Cotton T-Shirt",
        "category": "clothing",
        "description": "100% organic cotton, pre-shrunk, ultra-soft premium t-shirt. Available in multiple colors. Breathable and durable — perfect for everyday wear. Unisex fit.",
        "price": 24.99,
        "unit": "piece",
        "stock": 200.0,
        "image_emoji": "👕",
        "image_url": IMG["tshirt"],
    },
    {
        "name": "Casual Denim Jacket",
        "category": "clothing",
        "description": "Classic slim-fit denim jacket made from heavyweight washed denim. Features two chest pockets, button front, and a comfortable stretch lining. Timeless style for any season.",
        "price": 59.99,
        "unit": "piece",
        "stock": 90.0,
        "image_emoji": "🧥",
        "image_url": IMG["jacket"],
    },
    {
        "name": "Classic Running Sneakers",
        "category": "clothing",
        "description": "Lightweight and cushioned running sneakers with breathable mesh upper and non-slip rubber sole. Ergonomic design for all-day comfort. Suitable for running, gym, and casual wear.",
        "price": 44.99,
        "unit": "pair",
        "stock": 150.0,
        "image_emoji": "👟",
        "image_url": IMG["sneakers"],
    },
    # ── Home & Garden ─────────────────────────────────────────────────────────
    {
        "name": "Aromatherapy Candle Set (3-Pack)",
        "category": "home",
        "description": "Hand-poured soy wax candles with natural essential oils in Lavender, Vanilla, and Eucalyptus scents. 40-hour burn time each. Beautifully packaged — perfect as a gift.",
        "price": 19.99,
        "unit": "set",
        "stock": 100.0,
        "image_emoji": "🕯️",
        "image_url": IMG["candles"],
    },
    {
        "name": "Ceramic Coffee Mug",
        "category": "home",
        "description": "Large 16oz ceramic mug with a comfortable ergonomic handle. Dishwasher and microwave safe. Thick walls keep your drink hot longer. Minimalist design that goes with any kitchen.",
        "price": 14.99,
        "unit": "piece",
        "stock": 180.0,
        "image_emoji": "☕",
        "image_url": IMG["mug"],
    },
    {
        "name": "Indoor Succulent Plant Pot",
        "category": "home",
        "description": "Handcrafted ceramic pot with drainage hole and bamboo tray, perfect for succulents and small indoor plants. Adds a natural, calming touch to any desk, shelf, or windowsill.",
        "price": 22.99,
        "unit": "piece",
        "stock": 75.0,
        "image_emoji": "🪴",
        "image_url": IMG["plant"],
    },
]


def seed():
    init_db()
    db = SessionLocal()
    try:
        existing = db.query(Product).count()
        if existing == 0:
            for p in PRODUCTS:
                db.add(Product(**p))
            db.commit()
            print(f"Seeded {len(PRODUCTS)} products.")
        else:
            for p_data in PRODUCTS:
                db_prod = db.query(Product).filter(Product.name == p_data["name"]).first()
                if db_prod:
                    db_prod.image_url = p_data["image_url"]
            db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    seed()
