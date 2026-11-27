
def seed_database():
    if Product.query.count() == 0:
        sample_products = [
            ("Aero Wireless Headphones", "Immersive sound, soft ear cushions and long battery life.", 3499, "Electronics", "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=900", 18, True),
            ("Pulse Smart Watch", "A clean everyday smartwatch with fitness and notification features.", 4999, "Electronics", "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=900", 12, True),
            ("Everyday Backpack", "A lightweight backpack with organized storage for daily essentials.", 1799, "Lifestyle", "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=900", 25, True),
            ("Studio Desk Lamp", "Minimal desk lighting for focused work and study sessions.", 1299, "Home", "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=900", 15, False),
            ("Classic Running Shoes", "Comfortable shoes designed for daily movement.", 2999, "Fashion", "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=900", 20, True),
            ("Minimal Travel Bottle", "Reusable insulated bottle for work, travel and the gym.", 799, "Lifestyle", "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=900", 30, False),
            ("Mechanical Keyboard", "Tactile typing feel with a compact modern layout.", 2799, "Electronics", "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=900", 10, False),
            ("Ceramic Coffee Mug", "A simple ceramic mug for your everyday coffee break.", 499, "Home", "https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?w=900", 40, False),
        ]

        for name, description, price, category, image_url, stock, featured in sample_products:
            db.session.add(Product(
                name=name,
                description=description,
                price=price,
                category=category,
                image_url=image_url,
                stock=stock,
                featured=featured
            ))

    if not User.query.filter_by(email="admin@cloudcart.local").first():
        admin_user = User(
            name="CloudCart Admin",
            email="admin@cloudcart.local",
            is_admin=True
        )
        admin_user.set_password(os.environ.get("ADMIN_PASSWORD", "Admin@12345"))
        db.session.add(admin_user)

    db.session.commit()


with app.app_context():
    db.create_all()
    seed_database()


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG", "1") == "1")
