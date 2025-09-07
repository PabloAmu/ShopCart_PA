import streamlit as st

# Sample inventory with categories and images
default_inventory = {
    "Apples": {
        "price": 1.0,
        "stock": 10,
        "bogo": True,
        "category": "Fruits",
        "image": "https://upload.wikimedia.org/wikipedia/commons/1/15/Red_Apple.jpg"
    },
    "Bananas": {
        "price": 0.5,
        "stock": 20,
        "bogo": False,
        "category": "Fruits",
        "image": "https://upload.wikimedia.org/wikipedia/commons/8/8a/Banana-Single.jpg"
    },
    "Oranges": {
        "price": 0.8,
        "stock": 15,
        "bogo": False,
        "category": "Fruits",
        "image": "https://upload.wikimedia.org/wikipedia/commons/c/c4/Orange-Fruit-Pieces.jpg"
    }
}

# Initialize session state
if "cart" not in st.session_state:
    st.session_state.cart = {}
if "inventory" not in st.session_state:
    st.session_state.inventory = default_inventory.copy()
if "checkout_done" not in st.session_state:
    st.session_state.checkout_done = False
if "clear_done" not in st.session_state:
    st.session_state.clear_done = False

st.title("🛒 Shopping Cart")

# Product selection
product = st.selectbox("Select a product", list(st.session_state.inventory.keys()))
product_data = st.session_state.inventory[product]
available_stock = product_data["stock"]

# Show product image and category
st.image(product_data["image"], width=150)
st.caption(f"Category: {product_data['category']}")

# Quantity input with stock check
if available_stock > 0:
    quantity = st.number_input("Quantity", min_value=1, max_value=available_stock)
    if st.button("Add to Cart"):
        if product in st.session_state.cart:
            st.session_state.cart[product] += quantity
        else:
            st.session_state.cart[product] = quantity
        st.session_state.inventory[product]["stock"] -= quantity
        st.success(f"Added {quantity} {product}(s) to cart!")
else:
    st.warning(f"{product} is out of stock.")

# Coupon code input
coupon_code = st.text_input("Enter coupon code (e.g., SAVE10)", key="coupon")

# Display cart
st.subheader("🧾 Your Cart")
total = 0
if st.session_state.cart:
    for item, qty in st.session_state.cart.items():
        item_data = st.session_state.inventory[item]
        price = item_data["price"]
        bogo = item_data.get("bogo", False)
        payable_qty = qty // 2 + qty % 2 if bogo else qty
        subtotal = price * payable_qty
        total += subtotal
        st.write(f"{item}: {qty} (Pay for {payable_qty}) x ${price:.2f} = ${subtotal:.2f}")

    discount = 0
    if coupon_code.upper() == "SAVE10":
        discount = total * 0.10
        total -= discount
        st.success(f"Coupon applied: -${discount:.2f}")

    st.markdown(f"### 💰 Total: **${total:.2f}**")

    if st.button("Checkout"):
        st.session_state.cart = {}
        st.session_state.inventory = default_inventory.copy()
        st.session_state.checkout_done = True
else:
    st.info("Your cart is empty.")

# Show checkout confirmation
if st.session_state.checkout_done:
    st.success("✅ Thank you for your purchase!")
    st.balloons()
    st.session_state.checkout_done = False

# Clear cart button
if st.button("Clear Cart"):
    st.session_state.cart = {}
    st.session_state.inventory = default_inventory.copy()
    st.session_state.clear_done = True

# Show clear confirmation
if st.session_state.clear_done:
    st.success("Cart and inventory reset!")
    st.session_state.clear_done = False
