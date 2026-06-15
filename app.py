import streamlit as st

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="MiniStore",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# Custom CSS Styling
# ---------------------------------------------------------
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background-color: #f5f7fa;
    }

    /* Hero section */
    .hero {
        background: linear-gradient(135deg, #4F46E5, #7C3AED);
        padding: 40px;
        border-radius: 20px;
        color: white;
        margin-bottom: 30px;
        text-align: center;
    }

    .hero h1 {
        font-size: 42px;
        margin-bottom: 10px;
    }

    .hero p {
        font-size: 18px;
        opacity: 0.95;
    }

    /* Product card styling */
    .product-card {
        background-color: white;
        padding: 20px;
        border-radius: 16px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        margin-bottom: 20px;
        height: 320px;
        transition: transform 0.2s ease;
    }

    .product-card:hover {
        transform: translateY(-5px);
    }

    .product-category {
        color: #6B7280;
        font-size: 14px;
    }

    .product-name {
        font-size: 22px;
        font-weight: 700;
        margin-top: 10px;
        margin-bottom: 10px;
    }

    .product-price {
        color: #2563EB;
        font-size: 24px;
        font-weight: bold;
        margin-top: 10px;
    }

    .section-title {
        font-size: 28px;
        font-weight: bold;
        margin-top: 30px;
        margin-bottom: 20px;
    }

    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #ffffff;
    }

    .cart-box {
        background-color: #EEF2FF;
        padding: 15px;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Sample Product Data
# ---------------------------------------------------------
products = [
    {
        "name": "Wireless Bluetooth Headphones",
        "price": 79.99,
        "description": "Premium sound quality with active noise cancellation and 30-hour battery life.",
        "category": "Electronics"
    },
    {
        "name": "Smart Fitness Watch",
        "price": 129.99,
        "description": "Track workouts, heart rate, sleep, and receive smartphone notifications.",
        "category": "Wearables"
    },
    {
        "name": "Minimalist Backpack",
        "price": 54.99,
        "description": "Water-resistant backpack with laptop compartment and modern design.",
        "category": "Fashion"
    },
    {
        "name": "Portable Coffee Maker",
        "price": 39.99,
        "description": "Compact coffee maker perfect for travel and office use.",
        "category": "Home"
    },
    {
        "name": "Mechanical Keyboard",
        "price": 89.99,
        "description": "RGB backlit keyboard with tactile switches for productivity and gaming.",
        "category": "Electronics"
    },
    {
        "name": "Eco Water Bottle",
        "price": 24.99,
        "description": "Insulated stainless steel bottle that keeps drinks cold for 24 hours.",
        "category": "Lifestyle"
    }
]

# ---------------------------------------------------------
# Session State for Shopping Cart
# ---------------------------------------------------------
if "cart" not in st.session_state:
    st.session_state.cart = []

# ---------------------------------------------------------
# Sidebar
# ---------------------------------------------------------
st.sidebar.title("🛒 MiniStore")

# Category Filter
categories = ["All"] + sorted(
    list(set(product["category"] for product in products))
)

selected_category = st.sidebar.radio(
    "Browse Categories",
    categories
)

# ---------------------------------------------------------
# Shopping Cart Summary
# ---------------------------------------------------------
st.sidebar.markdown("---")
st.sidebar.subheader("Shopping Cart")

total_items = len(st.session_state.cart)
total_price = sum(item["price"] for item in st.session_state.cart)

st.sidebar.markdown(f"""
<div class="cart-box">
    <strong>Items:</strong> {total_items}<br>
    <strong>Total:</strong> ${total_price:.2f}
</div>
""", unsafe_allow_html=True)

# Optional: Display cart contents
if st.session_state.cart:
    st.sidebar.markdown("### Cart Items")
    for item in st.session_state.cart:
        st.sidebar.write(f"• {item['name']}")

# ---------------------------------------------------------
# Homepage Hero Section
# ---------------------------------------------------------
st.markdown("""
<div class="hero">
    <h1>🛍️ Welcome to MiniStore</h1>
    <p>
        Discover quality products carefully selected for your everyday lifestyle.
        Shop smarter with style and convenience.
    </p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Welcome Section
# ---------------------------------------------------------
st.write(
    """
    MiniStore is your demo e-commerce destination featuring a curated
    collection of modern products across multiple categories.
    Explore our featured items below and experience a clean shopping interface.
    """
)

# ---------------------------------------------------------
# Featured Products Section
# ---------------------------------------------------------
st.markdown(
    '<div class="section-title">Featured Products</div>',
    unsafe_allow_html=True
)

# Filter products based on selected category
if selected_category == "All":
    filtered_products = products
else:
    filtered_products = [
        product for product in products
        if product["category"] == selected_category
    ]

# ---------------------------------------------------------
# Product Grid Layout using st.columns
# ---------------------------------------------------------
# Display 3 product cards per row
for i in range(0, len(filtered_products), 3):
    cols = st.columns(3)

    for col, product in zip(cols, filtered_products[i:i+3]):
        with col:
            st.markdown(
                f"""
                <div class="product-card">
                    <div class="product-category">
                        {product['category']}
                    </div>

                    <div class="product-name">
                        {product['name']}
                    </div>

                    <p>
                        {product['description']}
                    </p>

                    <div class="product-price">
                        ${product['price']:.2f}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            # Add to cart button
            if st.button(
                f"Add to Cart",
                key=f"cart_{product['name']}"
            ):
                st.session_state.cart.append(product)
                st.success(
                    f"{product['name']} added to cart!"
                )
                st.rerun()

# ---------------------------------------------------------
# Footer
# ---------------------------------------------------------
st.markdown("---")
st.caption(
    "© 2026 MiniStore • Demo E-Commerce Website Built with Streamlit"
)