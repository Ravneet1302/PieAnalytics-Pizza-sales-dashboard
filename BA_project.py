# # -*- coding: utf-8 -*-
# """
# Created on Tue Nov  4 16:22:48 2025
# @author: Administrator
# """

# import streamlit as st
# import pandas as pd
# import plotly.express as px

# st.set_page_config(page_title="Pizza Sales Dashboard", page_icon="🍕", layout="wide")

# st.markdown("""
# <style>
#     .main-header {
#         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#         padding: 20px;
#         border-radius: 10px;
#         color: white;
#         text-align: center;
#         margin-bottom: 20px;
#     }
#     .metric-card {
#         background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
#         padding: 15px;
#         border-radius: 10px;
#         color: white;
#         text-align: center;
#         box-shadow: 0 4px 6px rgba(0,0,0,0.1);
#     }
#     .sidebar .sidebar-content {
#         background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
#     }
#     body {
#         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#         color: white;
#     }
#     .stApp {
#         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#     }
# </style>
# """, unsafe_allow_html=True)

# st.markdown("<div class='main-header'><h1>🍕 Pizza Sales Dashboard</h1><h3>by Your Name</h3></div>", unsafe_allow_html=True)

# # =========================
# # LOAD DATA
# # =========================
# @st.cache_data
# def load_data():
#     orders = pd.read_csv("orders.csv", encoding='latin1')
#     order_details = pd.read_csv("order_details.csv", encoding='latin1')
#     pizzas = pd.read_csv("pizzas.csv", encoding='latin1')
#     pizza_types = pd.read_csv("pizza_types.csv", encoding='latin1')

#     # Clean column names
#     orders.columns = orders.columns.str.lower().str.strip()
#     order_details.columns = order_details.columns.str.lower().str.strip()
#     pizzas.columns = pizzas.columns.str.lower().str.strip()
#     pizza_types.columns = pizza_types.columns.str.lower().str.strip()

#     # Merge all tables properly
#     df = (
#         order_details
#         .merge(orders, on="order_id", how="left")
#         .merge(pizzas, on="pizza_id", how="left")
#         .merge(pizza_types, on="pizza_type_id", how="left")
#     )

#     # Convert date and time
#     df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")
#     df["hour"] = pd.to_datetime(df["time"], format="%H:%M:%S", errors="coerce").dt.hour

#     # Create revenue column
#     df["revenue"] = df["quantity"] * df["price"]

#     return df

# df = load_data()

# # =========================
# # FILTER SIDEBAR
# # =========================
# st.sidebar.header("🔍 Filters")
# categories = st.sidebar.multiselect("Select Category", df["category"].dropna().unique(), default=df["category"].dropna().unique())
# sizes = st.sidebar.multiselect("Select Size", df["size"].dropna().unique(), default=df["size"].dropna().unique())

# # Date Range Filter
# min_date = df["date"].min().date()
# max_date = df["date"].max().date()
# start_date = st.sidebar.date_input("Start Date", min_date, min_value=min_date, max_value=max_date)
# end_date = st.sidebar.date_input("End Date", max_date, min_value=min_date, max_value=max_date)

# df_filtered = df[
#     (df["category"].isin(categories)) &
#     (df["size"].isin(sizes)) &
#     (df["date"].dt.date >= start_date) &
#     (df["date"].dt.date <= end_date)
# ]

# # =========================
# # KPI METRICS
# # =========================
# total_revenue = df_filtered["revenue"].sum()
# total_orders = df_filtered["order_id"].nunique()
# total_pizzas = df_filtered["quantity"].sum()
# avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
# avg_pizzas_per_day = df_filtered.groupby("date")["quantity"].sum().mean()

# col1, col2, col3, col4, col5 = st.columns(5)
# with col1:
#     if st.button("💰 Total Revenue"):
#         st.write(f"**Detailed Breakdown:**\n- Filtered Revenue: ${total_revenue:,.2f}")
#     st.metric("💰 Total Revenue", f"${total_revenue:,.2f}")
# with col2:
#     if st.button("🧾 Total Orders"):
#         st.write(f"**Detailed Breakdown:**\n- Unique Orders: {total_orders:,}")
#     st.metric("🧾 Total Orders", f"{total_orders:,}")
# with col3:
#     if st.button("🍕 Pizzas Sold"):
#         st.write(f"**Detailed Breakdown:**\n- Total Quantity: {total_pizzas:,}")
#     st.metric("🍕 Pizzas Sold", f"{total_pizzas:,}")
# with col4:
#     if st.button("💳 Avg Order Value"):
#         st.write(f"**Detailed Breakdown:**\n- Revenue / Orders: ${avg_order_value:,.2f}")
#     st.metric("💳 Avg Order Value", f"${avg_order_value:,.2f}")
# with col5:
#     if st.button("📅 Avg Pizzas/Day"):
#         st.write(f"**Detailed Breakdown:**\n- Daily Average: {avg_pizzas_per_day:.0f}")
#     st.metric("📅 Avg Pizzas/Day", f"{avg_pizzas_per_day:.0f}")

# st.markdown("---")

# # =========================
# # CHARTS
# # =========================

# # 1️⃣ Monthly Revenue Trend
# monthly_rev = df_filtered.groupby(df_filtered["date"].dt.to_period("M"))["revenue"].sum().reset_index()
# monthly_rev["date"] = monthly_rev["date"].astype(str)
# fig1 = px.line(monthly_rev, x="date", y="revenue", title="📈 Monthly Revenue Trend", markers=True, color_discrete_sequence=["#FF6B6B"])
# st.plotly_chart(fig1, width='stretch')

# # 2️⃣ Revenue by Category
# cat_rev = df_filtered.groupby("category")["revenue"].sum().reset_index()
# fig2 = px.pie(cat_rev, names="category", values="revenue", title="🍴 Revenue by Pizza Category", color_discrete_sequence=["#4ECDC4", "#45B7D1", "#96CEB4", "#FFEAA7", "#DDA0DD"])
# st.plotly_chart(fig2, width='stretch')

# # 3️⃣ Revenue by Pizza Size
# size_rev = df_filtered.groupby("size")["revenue"].sum().reset_index().sort_values("revenue", ascending=False)
# fig3 = px.bar(size_rev, x="size", y="revenue", title="📏 Revenue by Pizza Size", color="size", color_discrete_sequence=["#FF9FF3", "#FECA57", "#48DBFB", "#0ABDE3", "#10AC84"])
# st.plotly_chart(fig3, width='stretch')

# # 4️⃣ Top 5 Pizzas by Quantity
# if "name" in df_filtered.columns:
#     pizza_col = "name"
# elif "pizza_name" in df_filtered.columns:
#     pizza_col = "pizza_name"
# elif "pizza_type_name" in df_filtered.columns:
#     pizza_col = "pizza_type_name"
# else:
#     pizza_col = df_filtered.columns[0]  # fallback

# top_pizzas = (
#     df_filtered.groupby(pizza_col)["quantity"]
#     .sum()
#     .reset_index()
#     .sort_values("quantity", ascending=False)
#     .head(5)
# )
# fig4 = px.bar(top_pizzas, x=pizza_col, y="quantity", title="🏆 Top 5 Most Ordered Pizzas", color=pizza_col, color_discrete_sequence=["#FF7675", "#74B9FF", "#A29BFE", "#FD79A8", "#FDCB6E"])
# st.plotly_chart(fig4, width='stretch')

# # 5️⃣ Category Contribution to Total Revenue
# cat_contrib = (df_filtered.groupby("category")["revenue"].sum() / total_revenue * 100).reset_index(name="percentage")
# fig5 = px.pie(cat_contrib, names="category", values="percentage", title="📊 Category Contribution %", hole=0.4, color_discrete_sequence=["#FF9F43", "#EE5A24", "#009432", "#0652DD", "#9980FA"])
# st.plotly_chart(fig5, width='stretch')

# # 6️⃣ Hourly Sales Trend
# hourly_sales = df_filtered.groupby("hour")["revenue"].sum().reset_index()
# fig6 = px.bar(hourly_sales, x="hour", y="revenue", title="⏰ Revenue by Hour of Day", color="hour", color_continuous_scale="plasma")
# st.plotly_chart(fig6, width='stretch')

# # 7️⃣ Sales Heatmap (Day of Week vs Hour)
# df_filtered["day_of_week"] = df_filtered["date"].dt.day_name()
# heatmap_data = df_filtered.groupby(["day_of_week", "hour"])["revenue"].sum().reset_index()
# heatmap_data["day_of_week"] = pd.Categorical(heatmap_data["day_of_week"], categories=["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], ordered=True)
# heatmap_data = heatmap_data.sort_values("day_of_week")
# fig7 = px.density_heatmap(heatmap_data, x="hour", y="day_of_week", z="revenue", title="🔥 Sales Heatmap: Day vs Hour", color_continuous_scale="plasma")
# st.plotly_chart(fig7, width='stretch')

# # 8️⃣ Order Value vs Quantity Scatter Plot
# order_summary = df_filtered.groupby("order_id").agg({"revenue": "sum", "quantity": "sum"}).reset_index()
# fig8 = px.scatter(order_summary, x="quantity", y="revenue", title="📊 Order Value vs Quantity", color="revenue", color_continuous_scale="plasma", size="revenue")
# st.plotly_chart(fig8, width='stretch')

# # =========================
# # DATA EXPORT
# # =========================
# st.markdown("---")
# st.header("📥 Data Export")

# col1, col2 = st.columns(2)
# with col1:
#     if st.button("📊 Export Filtered Data as CSV"):
#         csv = df_filtered.to_csv(index=False)
#         st.download_button(
#             label="Download CSV",
#             data=csv,
#             file_name="filtered_pizza_sales.csv",
#             mime="text/csv"
#         )

# with col2:
#     if st.button("📈 Export Charts Summary as CSV"):
#         summary_data = {
#             "Metric": ["Total Revenue", "Total Orders", "Total Pizzas", "Avg Order Value", "Avg Pizzas/Day"],
#             "Value": [f"${total_revenue:,.2f}", f"{total_orders:,}", f"{total_pizzas:,}", f"${avg_order_value:,.2f}", f"{avg_pizzas_per_day:.0f}"]
#         }
#         summary_df = pd.DataFrame(summary_data)
#         csv_summary = summary_df.to_csv(index=False)
#         st.download_button(
#             label="Download Summary CSV",
#             data=csv_summary,
#             file_name="pizza_sales_summary.csv",
#             mime="text/csv"
#         )

# # =========================
# # FOOTER
# # =========================
# st.markdown("---")
# st.markdown(
#     "<p style='text-align:center; color:#6c757d;'>📊 Developed with ❤️ using Streamlit & Plotly | © 2025</p>",
#     unsafe_allow_html=True
# )



# -*- coding: utf-8 -*-
"""
Created on Tue Nov  4 16:22:48 2025
@author: Administrator
"""

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Pizza Sales Dashboard", page_icon="🍕", layout="wide")

st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 20px;
    }
    .metric-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 15px;
        border-radius: 10px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .sidebar .sidebar-content {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
    }
    body {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
</style>
""", unsafe_allow_html=True)

# REMOVED "by Your Name" BELOW
st.markdown("<div class='main-header'><h1>🍕 Pizza Sales Dashboard</h1></div>", unsafe_allow_html=True)

# =========================
# LOAD DATA
# =========================
@st.cache_data
def load_data():
    orders = pd.read_csv("orders.csv", encoding='latin1')
    order_details = pd.read_csv("order_details.csv", encoding='latin1')
    pizzas = pd.read_csv("pizzas.csv", encoding='latin1')
    pizza_types = pd.read_csv("pizza_types.csv", encoding='latin1')

    # Clean column names
    orders.columns = orders.columns.str.lower().str.strip()
    order_details.columns = order_details.columns.str.lower().str.strip()
    pizzas.columns = pizzas.columns.str.lower().str.strip()
    pizza_types.columns = pizza_types.columns.str.lower().str.strip()

    # Merge all tables properly
    df = (
        order_details
        .merge(orders, on="order_id", how="left")
        .merge(pizzas, on="pizza_id", how="left")
        .merge(pizza_types, on="pizza_type_id", how="left")
    )

    # Convert date and time
    df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")
    df["hour"] = pd.to_datetime(df["time"], format="%H:%M:%S", errors="coerce").dt.hour

    # Create revenue column
    df["revenue"] = df["quantity"] * df["price"]

    return df

df = load_data()

# =========================
# FILTER SIDEBAR
# =========================
st.sidebar.header("🔍 Filters")
categories = st.sidebar.multiselect("Select Category", df["category"].dropna().unique(), default=df["category"].dropna().unique())
sizes = st.sidebar.multiselect("Select Size", df["size"].dropna().unique(), default=df["size"].dropna().unique())

# Date Range Filter
min_date = df["date"].min().date()
max_date = df["date"].max().date()
start_date = st.sidebar.date_input("Start Date", min_date, min_value=min_date, max_value=max_date)
end_date = st.sidebar.date_input("End Date", max_date, min_value=min_date, max_value=max_date)

df_filtered = df[
    (df["category"].isin(categories)) &
    (df["size"].isin(sizes)) &
    (df["date"].dt.date >= start_date) &
    (df["date"].dt.date <= end_date)
]

# =========================
# KPI METRICS
# =========================
total_revenue = df_filtered["revenue"].sum()
total_orders = df_filtered["order_id"].nunique()
total_pizzas = df_filtered["quantity"].sum()
avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
avg_pizzas_per_day = df_filtered.groupby("date")["quantity"].sum().mean()

col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    if st.button("💰 Total Revenue"):
        st.write(f"**Detailed Breakdown:**\n- Filtered Revenue: ${total_revenue:,.2f}")
    st.metric("💰 Total Revenue", f"${total_revenue:,.2f}")
with col2:
    if st.button("🧾 Total Orders"):
        st.write(f"**Detailed Breakdown:**\n- Unique Orders: {total_orders:,}")
    st.metric("🧾 Total Orders", f"{total_orders:,}")
with col3:
    if st.button("🍕 Pizzas Sold"):
        st.write(f"**Detailed Breakdown:**\n- Total Quantity: {total_pizzas:,}")
    st.metric("🍕 Pizzas Sold", f"{total_pizzas:,}")
with col4:
    if st.button("💳 Avg Order Value"):
        st.write(f"**Detailed Breakdown:**\n- Revenue / Orders: ${avg_order_value:,.2f}")
    st.metric("💳 Avg Order Value", f"${avg_order_value:,.2f}")
with col5:
    if st.button("📅 Avg Pizzas/Day"):
        st.write(f"**Detailed Breakdown:**\n- Daily Average: {avg_pizzas_per_day:.0f}")
    st.metric("📅 Avg Pizzas/Day", f"{avg_pizzas_per_day:.0f}")

st.markdown("---")

# =========================
# CHARTS
# =========================

# 1️⃣ Monthly Revenue Trend
monthly_rev = df_filtered.groupby(df_filtered["date"].dt.to_period("M"))["revenue"].sum().reset_index()
monthly_rev["date"] = monthly_rev["date"].astype(str)
fig1 = px.line(monthly_rev, x="date", y="revenue", title="📈 Monthly Revenue Trend", markers=True, color_discrete_sequence=["#FF6B6B"])
st.plotly_chart(fig1, width='stretch')

# 2️⃣ Revenue by Category
cat_rev = df_filtered.groupby("category")["revenue"].sum().reset_index()
fig2 = px.pie(cat_rev, names="category", values="revenue", title="🍴 Revenue by Pizza Category", color_discrete_sequence=["#4ECDC4", "#45B7D1", "#96CEB4", "#FFEAA7", "#DDA0DD"])
st.plotly_chart(fig2, width='stretch')

# 3️⃣ Revenue by Pizza Size
size_rev = df_filtered.groupby("size")["revenue"].sum().reset_index().sort_values("revenue", ascending=False)
fig3 = px.bar(size_rev, x="size", y="revenue", title="📏 Revenue by Pizza Size", color="size", color_discrete_sequence=["#FF9FF3", "#FECA57", "#48DBFB", "#0ABDE3", "#10AC84"])
st.plotly_chart(fig3, width='stretch')

# 4️⃣ Top 5 Pizzas by Quantity
if "name" in df_filtered.columns:
    pizza_col = "name"
elif "pizza_name" in df_filtered.columns:
    pizza_col = "pizza_name"
elif "pizza_type_name" in df_filtered.columns:
    pizza_col = "pizza_type_name"
else:
    pizza_col = df_filtered.columns[0]  # fallback

top_pizzas = (
    df_filtered.groupby(pizza_col)["quantity"]
    .sum()
    .reset_index()
    .sort_values("quantity", ascending=False)
    .head(5)
)
fig4 = px.bar(top_pizzas, x=pizza_col, y="quantity", title="🏆 Top 5 Most Ordered Pizzas", color=pizza_col, color_discrete_sequence=["#FF7675", "#74B9FF", "#A29BFE", "#FD79A8", "#FDCB6E"])
st.plotly_chart(fig4, width='stretch')

# 5️⃣ Category Contribution to Total Revenue
cat_contrib = (df_filtered.groupby("category")["revenue"].sum() / total_revenue * 100).reset_index(name="percentage")
fig5 = px.pie(cat_contrib, names="category", values="percentage", title="📊 Category Contribution %", hole=0.4, color_discrete_sequence=["#FF9F43", "#EE5A24", "#009432", "#0652DD", "#9980FA"])
st.plotly_chart(fig5, width='stretch')

# 6️⃣ Hourly Sales Trend
hourly_sales = df_filtered.groupby("hour")["revenue"].sum().reset_index()
fig6 = px.bar(hourly_sales, x="hour", y="revenue", title="⏰ Revenue by Hour of Day", color="hour", color_continuous_scale="plasma")
st.plotly_chart(fig6, width='stretch')

# 7️⃣ Sales Heatmap (Day of Week vs Hour)
df_filtered["day_of_week"] = df_filtered["date"].dt.day_name()
heatmap_data = df_filtered.groupby(["day_of_week", "hour"])["revenue"].sum().reset_index()
heatmap_data["day_of_week"] = pd.Categorical(heatmap_data["day_of_week"], categories=["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], ordered=True)
heatmap_data = heatmap_data.sort_values("day_of_week")
fig7 = px.density_heatmap(heatmap_data, x="hour", y="day_of_week", z="revenue", title="🔥 Sales Heatmap: Day vs Hour", color_continuous_scale="plasma")
st.plotly_chart(fig7, width='stretch')

# 8️⃣ Order Value vs Quantity Scatter Plot
order_summary = df_filtered.groupby("order_id").agg({"revenue": "sum", "quantity": "sum"}).reset_index()
fig8 = px.scatter(order_summary, x="quantity", y="revenue", title="📊 Order Value vs Quantity", color="revenue", color_continuous_scale="plasma", size="revenue")
st.plotly_chart(fig8, width='stretch')

# =========================
# DATA EXPORT
# =========================
st.markdown("---")
st.header("📥 Data Export")

col1, col2 = st.columns(2)
with col1:
    if st.button("📊 Export Filtered Data as CSV"):
        csv = df_filtered.to_csv(index=False)
        st.download_button(
            label="Download CSV",
            data=csv,
            file_name="filtered_pizza_sales.csv",
            mime="text/csv"
        )

with col2:
    if st.button("📈 Export Charts Summary as CSV"):
        summary_data = {
            "Metric": ["Total Revenue", "Total Orders", "Total Pizzas", "Avg Order Value", "Avg Pizzas/Day"],
            "Value": [f"${total_revenue:,.2f}", f"{total_orders:,}", f"{total_pizzas:,}", f"${avg_order_value:,.2f}", f"{avg_pizzas_per_day:.0f}"]
        }
        summary_df = pd.DataFrame(summary_data)
        csv_summary = summary_df.to_csv(index=False)
        st.download_button(
            label="Download Summary CSV",
            data=csv_summary,
            file_name="pizza_sales_summary.csv",
            mime="text/csv"
        )

# =========================
# FOOTER
# =========================
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:#6c757d;'>📊 Developed with ❤️ using Streamlit & Plotly | © 2025</p>",
    unsafe_allow_html=True
)
