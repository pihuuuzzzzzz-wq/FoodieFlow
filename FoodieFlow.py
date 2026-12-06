import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime
import json

# ---------------------------------------------------------
# FOODIEFLOW - Class 12 Informatics Practices Project
# Python + Streamlit + Pandas + Matplotlib + CSV (No SQL)
# ---------------------------------------------------------

st.set_page_config(
    page_title="FoodieFlow | A Little Pink Café",
    page_icon="🎀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Files used for simple CSV storage ----------
APP_DIR = Path(__file__).parent
ORDERS_FILE = APP_DIR / "foodieflow_orders.csv"
REVIEWS_FILE = APP_DIR / "foodieflow_reviews.csv"

# ---------- Dreamy pink café styling ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

:root {
    --pink: #d982a2;
    --deep: #9f5573;
    --blush: #f8e5ec;
    --cream: #fffaf5;
    --ink: #563d49;
}
.stApp {
    background: linear-gradient(135deg, #fffaf7 0%, #fff0f5 48%, #fff9f1 100%);
    color: var(--ink);
    font-family: 'DM Sans', sans-serif;
}
h1, h2, h3 {
    color: #8e4d68 !important;
    font-family: 'Playfair Display', serif !important;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f9e4ec 0%, #fff5f0 100%);
    border-right: 1px solid #f0cfdb;
}
[data-testid="stSidebar"] * { color: #75465b; }
.stButton > button {
    background: linear-gradient(135deg, #d982a2, #bd6d8d);
    color: white;
    border: 0;
    border-radius: 18px;
    padding: 0.55rem 1.15rem;
    font-weight: 700;
    box-shadow: 0 5px 14px #d982a233;
    transition: all .2s ease;
}
.stButton > button:hover {
    background: #a95778;
    color: white;
    transform: translateY(-2px);
    box-shadow: 0 8px 18px #a9577833;
}
div[data-testid="stMetric"] {
    background: #ffffffcc;
    border: 1px solid #f1d5df;
    border-radius: 18px;
    padding: 15px;
    box-shadow: 0 5px 18px #9f557310;
}
div[data-testid="stTextInput"] input,
div[data-testid="stNumberInput"] input,
div[data-testid="stSelectbox"] div {
    border-radius: 12px;
}
.pink-hero {
    background: linear-gradient(120deg, #f6dce6, #fff5ed);
    border: 1px solid #edc8d6;
    border-radius: 26px;
    padding: 30px 32px;
    box-shadow: 0 10px 28px #9f557315;
    margin-bottom: 18px;
}
.pink-hero h1 { margin: 0; font-size: 2.55rem; }
.pink-hero p { color: #795568; font-size: 1.05rem; margin-bottom: 0; }
.food-card {
    background: #ffffffd9;
    border: 1px solid #f0d6df;
    border-radius: 20px;
    padding: 18px;
    margin-bottom: 12px;
    box-shadow: 0 6px 20px #9f557310;
    min-height: 190px;
}
.food-emoji { font-size: 2.5rem; }
.soft-note {
    background: #fff7f3;
    border: 1px solid #f0d9d0;
    border-radius: 16px;
    padding: 14px 18px;
}
div[data-testid="stDataFrame"] {
    border: 1px solid #f0d6df;
    border-radius: 14px;
    overflow: hidden;
}
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ---------- Food data (Pandas DataFrame) ----------
food_data = {
    "Food ID": [101, 102, 103, 104, 105, 106],
    "Food Name": ["Pizza", "Burger", "Pasta", "Sandwich", "Momos", "Fries"],
    "Category": ["Italian", "Fast Food", "Italian", "Snacks", "Chinese", "Snacks"],
    "Price": [250, 120, 180, 90, 100, 80],
    "Quantity": [20, 30, 15, 25, 40, 35],
    "Emoji": ["🍕", "🍔", "🍝", "🥪", "🥟", "🍟"]
}
df = pd.DataFrame(food_data)

# ---------- Utility functions ----------
def read_csv_safely(path, columns):
    if path.exists():
        try:
            data = pd.read_csv(path)
            for col in columns:
                if col not in data.columns:
                    data[col] = ""
            return data[columns]
        except Exception:
            pass
    return pd.DataFrame(columns=columns)

def save_csv(data, path):
    data.to_csv(path, index=False)

ORDER_COLUMNS = ["Order ID", "Date & Time", "Customer", "Food Name", "Quantity", "Unit Price", "Total", "Status"]
REVIEW_COLUMNS = ["Date", "Customer", "Rating", "Review"]
orders = read_csv_safely(ORDERS_FILE, ORDER_COLUMNS)
reviews = read_csv_safely(REVIEWS_FILE, REVIEW_COLUMNS)

# ---------- Session state ----------
if "cart" not in st.session_state:
    st.session_state.cart = {}
if "customer_name" not in st.session_state:
    st.session_state.customer_name = ""
if "notice" not in st.session_state:
    st.session_state.notice = ""

# ---------- Sidebar navigation ----------
st.sidebar.markdown("<div style='text-align:center;font-size:2.4rem'>🎀</div>", unsafe_allow_html=True)
st.sidebar.title("FoodieFlow Café")
st.sidebar.caption("a little café, a lot of love ♡")
page = st.sidebar.radio(
    "EXPLORE",
    ["Home", "Food Menu", "Shopping Cart", "Order History", "Customer Reviews",
     "Sales Dashboard", "Admin Panel", "About & Team", "Customer Care", "Privacy Policy"]
)
st.sidebar.markdown("---")
st.session_state.customer_name = st.sidebar.text_input(
    "Your name", value=st.session_state.customer_name, placeholder="Enter your name"
)
st.sidebar.markdown("<div class='soft-note'>♡ Fresh bites • happy hearts • sweet moments ♡</div>", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown("""
<div class="pink-hero">
    <h1>🎀 FoodieFlow</h1>
    <p>Your dreamy little food café · freshly made, lovingly served ✨</p>
</div>
""", unsafe_allow_html=True)

if st.session_state.notice:
    st.success(st.session_state.notice)
    st.session_state.notice = ""

# ---------- HOME ----------
if page == "Home":
    st.markdown("## Welcome to your happy place ♡")
    st.write("A cosy little corner for your favourite comfort food. Pick a treat, add it to your cart, and let the good mood flow!")
    c1, c2, c3 = st.columns(3)
    c1.metric("Food varieties", len(df))
    c2.metric("Available stock", int(df["Quantity"].sum()))
    c3.metric("Average price", f"₹{df['Price'].mean():.0f}")
    st.markdown("### Little café favourites")
    cols = st.columns(3)
    for i, row in df.head(3).iterrows():
        with cols[i]:
            st.markdown(f"""
            <div class="food-card">
                <div class="food-emoji">{row['Emoji']}</div>
                <h3>{row['Food Name']}</h3>
                <p>{row['Category']}</p>
                <b>₹{row['Price']}</b>
            </div>
            """, unsafe_allow_html=True)
    st.info("Choose **Food Menu** from the sidebar to explore all treats and add them to your cart.")

# ---------- FOOD MENU ----------
elif page == "Food Menu":
    st.markdown("## The menu ✨")
    search = st.text_input("🔎 Search for your favourite food")
    category = st.selectbox("Filter by category", ["All"] + sorted(df["Category"].unique().tolist()))
    menu_df = df.copy()
    if search:
        menu_df = menu_df[menu_df["Food Name"].str.contains(search, case=False, na=False)]
    if category != "All":
        menu_df = menu_df[menu_df["Category"] == category]
    if menu_df.empty:
        st.warning("No matching food found. Try another search.")
    else:
        for start in range(0, len(menu_df), 2):
            cols = st.columns(2)
            for col, (_, row) in zip(cols, menu_df.iloc[start:start+2].iterrows()):
                with col:
                    st.markdown(f"""
                    <div class="food-card">
                        <div class="food-emoji">{row['Emoji']}</div>
                        <h3>{row['Food Name']}</h3>
                        <p>{row['Category']} · {int(row['Quantity'])} available</p>
                        <h3>₹{int(row['Price'])}</h3>
                    </div>
                    """, unsafe_allow_html=True)
                    qty = st.number_input(
                        f"Quantity for {row['Food Name']}", min_value=1, max_value=20,
                        value=1, key=f"qty_{int(row['Food ID'])}"
                    )
                    if st.button(f"♡ Add {row['Food Name']}", key=f"add_{int(row['Food ID'])}"):
                        current = st.session_state.cart.get(row["Food Name"], 0)
                        st.session_state.cart[row["Food Name"]] = current + int(qty)
                        st.success(f"{row['Food Name']} added to your cart!")

# ---------- CART / CHECKOUT ----------
elif page == "Shopping Cart":
    st.markdown("## Your little basket 🛍️")
    if not st.session_state.cart:
        st.info("Your cart is waiting for something yummy. Visit Food Menu to add a treat!")
    else:
        cart_rows = []
        for food_name, qty in list(st.session_state.cart.items()):
            food_row = df[df["Food Name"] == food_name].iloc[0]
            unit_price = int(food_row["Price"])
            cart_rows.append({"Food Name": food_name, "Quantity": qty, "Unit Price": unit_price, "Subtotal": qty * unit_price})
        cart_df = pd.DataFrame(cart_rows)
        st.dataframe(cart_df, use_container_width=True, hide_index=True)
        total = int(cart_df["Subtotal"].sum())
        st.markdown(f"### Total: ₹{total}")
        st.markdown("### Checkout details")
        customer = st.text_input("Customer name", value=st.session_state.customer_name, key="checkout_name")
        if st.button("🎀 Confirm my order"):
            if not customer.strip():
                st.error("Please enter your name before checkout.")
            else:
                new_rows = []
                for item in cart_rows:
                    new_rows.append({
                        "Order ID": f"FF{datetime.now().strftime('%Y%m%d%H%M%S')}{len(new_rows)+1}",
                        "Date & Time": datetime.now().strftime("%d-%m-%Y %H:%M"),
                        "Customer": customer.strip(),
                        "Food Name": item["Food Name"],
                        "Quantity": item["Quantity"],
                        "Unit Price": item["Unit Price"],
                        "Total": item["Subtotal"],
                        "Status": "Received"
                    })
                updated = pd.concat([orders, pd.DataFrame(new_rows)], ignore_index=True)
                save_csv(updated, ORDERS_FILE)
                st.session_state.cart = {}
                st.session_state.customer_name = customer.strip()
                st.session_state.notice = "Your order has been placed successfully. Thank you for choosing FoodieFlow! ♡"
                st.rerun()
        if st.button("Clear cart"):
            st.session_state.cart = {}
            st.rerun()

# ---------- ORDER HISTORY ----------
elif page == "Order History":
    st.markdown("## Little order diary 💌")
    if orders.empty:
        st.info("No orders yet. Your first café order will appear here!")
    else:
        customer_filter = st.text_input("Enter your name to find your orders", value=st.session_state.customer_name)
        if customer_filter.strip():
            customer_orders = orders[orders["Customer"].astype(str).str.lower() == customer_filter.strip().lower()]
            if customer_orders.empty:
                st.info("No orders found for that name.")
            else:
                st.dataframe(customer_orders, use_container_width=True, hide_index=True)
                st.write(f"Total spent: **₹{pd.to_numeric(customer_orders['Total'], errors='coerce').fillna(0).sum():.0f}**")
        else:
            st.caption("Enter the customer name in the box to view order history.")

# ---------- CUSTOMER REVIEWS ----------
elif page == "Customer Reviews":
    st.markdown("## Notes from our lovely customers 💗")
    with st.form("review_form"):
        review_name = st.text_input("Your name", value=st.session_state.customer_name)
        rating = st.select_slider("Your rating", options=[1, 2, 3, 4, 5], value=5)
        review_text = st.text_area("Share your experience")
        submitted = st.form_submit_button("Send my review ♡")
        if submitted:
            if not review_name.strip() or not review_text.strip():
                st.error("Please enter your name and a review.")
            else:
                new_review = pd.DataFrame([{
                    "Date": datetime.now().strftime("%d-%m-%Y"),
                    "Customer": review_name.strip(),
                    "Rating": rating,
                    "Review": review_text.strip()
                }])
                updated_reviews = pd.concat([reviews, new_review], ignore_index=True)
                save_csv(updated_reviews, REVIEWS_FILE)
                st.success("Thank you for sharing a little love!")
                st.rerun()
    st.markdown("### Customer love")
    if reviews.empty:
        st.caption("Be the first to leave a review!")
    else:
        for _, review in reviews.iloc[::-1].iterrows():
            stars = "★" * int(review["Rating"]) + "☆" * (5 - int(review["Rating"]))
            st.markdown(f"""
            <div class="food-card">
                <b>{review['Customer']}</b> <span style="color:#c77b98">{stars}</span>
                <p>{review['Review']}</p>
                <small>{review['Date']}</small>
            </div>
            """, unsafe_allow_html=True)

# ---------- SALES DASHBOARD ----------
elif page == "Sales Dashboard":
    st.markdown("## Café numbers & sweet little stats 📊")
    if orders.empty:
        st.info("Sales charts will appear after the first order is placed.")
    else:
        sales = orders.copy()
        sales["Total"] = pd.to_numeric(sales["Total"], errors="coerce").fillna(0)
        sales["Quantity"] = pd.to_numeric(sales["Quantity"], errors="coerce").fillna(0)
        total_revenue = sales["Total"].sum()
        total_orders = sales["Order ID"].nunique()
        total_items = sales["Quantity"].sum()
        a, b, c = st.columns(3)
        a.metric("Total revenue", f"₹{total_revenue:.0f}")
        b.metric("Order entries", int(total_orders))
        c.metric("Items sold", int(total_items))

        item_sales = sales.groupby("Food Name")["Quantity"].sum().sort_values(ascending=False)
        st.markdown("### Most-loved treats")
        fig, ax = plt.subplots(figsize=(8, 4))
        item_sales.plot(kind="bar", ax=ax, color="#d982a2", edgecolor="#9f5573")
        ax.set_ylabel("Quantity sold")
        ax.set_xlabel("Food item")
        ax.set_title("Food items sold")
        ax.set_facecolor("#fffaf7")
        fig.patch.set_facecolor("#fffaf7")
        plt.xticks(rotation=25, ha="right")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

        st.markdown("### Revenue by food item")
        revenue = sales.groupby("Food Name")["Total"].sum().sort_values(ascending=False)
        fig2, ax2 = plt.subplots(figsize=(7, 4))
        revenue.plot(kind="pie", autopct="%1.1f%%", ax=ax2, colors=["#e9a9bf", "#f5cbd8", "#f8dfd1", "#d9b6c5", "#f2b7c8", "#ead9e0"])
        ax2.set_ylabel("")
        ax2.set_title("Revenue share")
        fig2.patch.set_facecolor("#fffaf7")
        st.pyplot(fig2)
        plt.close(fig2)
        st.markdown("### All order records")
        st.dataframe(sales, use_container_width=True, hide_index=True)

# ---------- ADMIN PANEL ----------
elif page == "Admin Panel":
    st.markdown("## Café owner corner 🔐")
    st.caption("For classroom demonstration only. This simple password is not production-grade security.")
    password = st.text_input("Admin password", type="password")
    if password == "pinkcafe123":
        st.success("Welcome, café owner!")
        if orders.empty:
            st.info("No customer orders have been placed yet.")
        else:
            admin_orders = orders.copy()
            st.dataframe(admin_orders, use_container_width=True, hide_index=True)
            st.download_button(
                "Download orders CSV",
                data=admin_orders.to_csv(index=False).encode("utf-8"),
                file_name="foodieflow_orders.csv",
                mime="text/csv"
            )
        st.markdown("### Customer list")
        if orders.empty:
            st.caption("Customers will appear after placing orders.")
        else:
            customer_list = pd.DataFrame({"Customer": sorted(orders["Customer"].dropna().astype(str).unique())})
            st.dataframe(customer_list, use_container_width=True, hide_index=True)
        st.markdown("### Update order status")
        if not orders.empty:
            order_ids = orders["Order ID"].astype(str).tolist()
            chosen_id = st.selectbox("Choose order", order_ids)
            new_status = st.selectbox("New status", ["Received", "Preparing", "Out for delivery", "Delivered", "Cancelled"])
            if st.button("Update status"):
                changed = orders.copy()
                changed.loc[changed["Order ID"].astype(str) == chosen_id, "Status"] = new_status
                save_csv(changed, ORDERS_FILE)
                st.success("Order status updated.")
                st.rerun()
    else:
        st.info("Enter the demo admin password to open owner controls.")

# ---------- ABOUT & TEAM ----------
elif page == "About & Team":
    st.markdown("## A little about FoodieFlow ♡")
    st.write("FoodieFlow is a food ordering and management application created as a Class 12 Informatics Practices project. It demonstrates how Python, Streamlit, Pandas and Matplotlib can work together in a simple food-service system.")
    st.markdown("### Project objectives")
    st.write("- Display food items, categories, prices and available quantities.")
    st.write("- Allow customers to add food to a cart and place orders.")
    st.write("- Store order and review records in CSV files.")
    st.write("- Analyse order data and display charts.")
    st.markdown("### Meet the project team")
    st.info("Add your actual name, school name and team members here before printing/submitting the project.")
    developer = st.text_input("Project developer name")
    school = st.text_input("School name")
    if st.button("Save team details for this session"):
        st.success("Details noted for this session. Add the confirmed names to your final project report.")

# ---------- CUSTOMER CARE ----------
elif page == "Customer Care":
    st.markdown("## We're here to help 💌")
    st.write("For this school demonstration, use the form below to describe a question or issue.")
    with st.form("support_form"):
        support_name = st.text_input("Your name")
        support_message = st.text_area("How can we help?")
        sent = st.form_submit_button("Submit query")
        if sent:
            if support_name.strip() and support_message.strip():
                st.success("Your query has been noted for this demo. No message is sent externally.")
            else:
                st.error("Please complete both fields.")

# ---------- PRIVACY POLICY ----------
elif page == "Privacy Policy":
    st.markdown("## Your privacy matters ♡")
    st.write("This is an educational demonstration project. Order and review details are stored in CSV files in the project folder on the computer running the app.")
    st.write("- Do not enter real passwords, payment details or sensitive personal information.")
    st.write("- The admin password is a simple classroom demo feature, not secure authentication.")
    st.write("- Data files should be handled carefully and removed when no longer needed.")
    st.write("- No real payment is processed by this application.")

st.sidebar.markdown("---")
st.sidebar.caption("Made with Python, Pandas & Matplotlib ♡")
