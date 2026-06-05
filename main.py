import streamlit as st
import pandas as pd
import numpy as np

# 1. إعدادات الصفحة بتصميم SaaS المريح للعين
st.set_page_config(
    page_title="Smart Savings Planner", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# تخصيص واجهة المستخدم بألوان هادئة ومتزنة تمنع إجهاد العين
st.markdown("""
    <style>
    .stApp {
        background-color: #0F172A;
        color: #E2E8F0;
    }
    h1 {
        color: #10B981 !important; /* لون أخضر مالي مريح */
        font-family: 'Segoe UI', system-ui, sans-serif;
        font-weight: 600;
        font-size: 2rem !important;
    }
    h2 {
        color: #F8FAFC !important;
        font-size: 1.4rem !important;
        font-weight: 500;
    }
    /* كروت عرض المؤشرات المالية */
    .metric-card {
        background-color: #1E293B;
        border-radius: 8px;
        padding: 18px;
        border: 1px solid #334155;
        text-align: center;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }
    .metric-label {
        color: #94A3B8;
        font-size: 12px;
        text-transform: uppercase;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 6px;
    }
    .metric-value {
        color: #10B981;
        font-size: 24px;
        font-weight: 700;
    }
    /* حاويات الرسوم البيانية */
    .chart-box {
        background-color: #1E293B;
        border-radius: 8px;
        padding: 20px;
        border: 1px solid #334155;
        margin-bottom: 20px;
    }
    .status-box {
        background-color: #1E293B; 
        padding: 15px; 
        border-radius: 8px; 
        border-left: 4px solid #38BDF8;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. الشريط الجانبي الثابت للمدخلات (Sidebar Control Panel)
with st.sidebar:
    st.markdown("<h2 style='color: #10B981; margin-bottom: 0;'>💰 Financial Inputs</h2>", unsafe_allow_html=True)
    st.write("Configure your monthly budget parameters.")
    st.divider()
    
    # مدخلات المستخدم الأساسية
    monthly_income = st.number_input("Monthly Income ($):", min_value=0.0, value=5000.0, step=100.0)
    savings_target_percentage = st.slider("Savings Target Percentage (%):", min_value=5, max_value=90, value=20)
    
    st.divider()
    st.markdown("<h3 style='color: #E2E8F0; font-size: 1.1rem;'>📊 Fixed Expenses</h3>", unsafe_allow_html=True)
    rent_expense = st.number_input("Rent / Housing ($):", min_value=0.0, value=1200.0)
    utilities_expense = st.number_input("Utilities & Bills ($):", min_value=0.0, value=300.0)
    food_expense = st.number_input("Groceries & Food ($):", min_value=0.0, value=500.0)
    other_expense = st.number_input("Other Expenses ($):", min_value=0.0, value=400.0)
    
    st.divider()
    st.markdown("🔹 **System:** `Smart Planner V2`")
    st.markdown("👨‍💻 **Developer:** `Adham`")

# الحسابات المالية الخلفية (Back-end Calculations)
total_expenses = rent_expense + utilities_expense + food_expense + other_expense
calculated_savings_target = monthly_income * (savings_target_percentage / 100)
net_remaining = monthly_income - total_expenses

# 3. الصفحة الرئيسية (Main Application Screen)
st.markdown("<h1>📊 Smart Savings Planner & Financial Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #94A3B8; font-size: 14px; margin-top: -10px;'>An automated execution environment to plan budgets, analyze expenses, and forecast long-term wealth compounding.</p>", unsafe_allow_html=True)
st.divider()

# --- كروت الأداء العلوية (Executive Financial Cards) ---
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Total Income</div><div class="metric-value">${monthly_income:,.2f}</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Total Expenses</div><div class="metric-value" style="color: #EF4444;">${total_expenses:,.2f}</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Savings Target</div><div class="metric-value" style="color: #38BDF8;">${calculated_savings_target:,.2f}</div></div>', unsafe_allow_html=True)
with col4:
    remaining_color = "#10B981" if net_remaining >= 0 else "#EF4444"
    st.markdown(f'<div class="metric-card"><div class="metric-label">Net Remaining</div><div class="metric-value" style="color: {remaining_color};">${net_remaining:,.2f}</div></div>', unsafe_allow_html=True)

st.write("")
st.divider()

# --- قسم التحليل البصري والتوزيع (Charts Section) ---
st.markdown("<h2>📊 Budget Allocation & Expense Distribution</h2>", unsafe_allow_html=True)
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.markdown('<div class="chart-box">', unsafe_allow_html=True)
    st.markdown("<p style='color: #94A3B8; font-size: 14px; font-weight: 500; margin-bottom: 15px;'>Expense Breakdown Analysis</p>", unsafe_allow_html=True)
    
    # تجهيز داتا توزيع المصاريف
    expense_data = pd.DataFrame({
        'Expense Category': ['Rent/Housing', 'Utilities', 'Groceries', 'Other'],
        'Amount ($)': [rent_expense, utilities_expense, food_expense, other_expense]
    }).set_index('Expense Category')
    
    st.bar_chart(expense_data, color="#38BDF8", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with chart_col2:
    st.markdown('<div class="chart-box">', unsafe_allow_html=True)
    st.markdown("<p style='color: #94A3B8; font-size: 14px; font-weight: 500; margin-bottom: 15px;'>Financial Health Check</p>", unsafe_allow_html=True)
    
    if net_remaining >= calculated_savings_target:
        st.success(f"🎉 Excellent! You are safely meeting your {savings_target_percentage}% savings goal with an extra ${net_remaining - calculated_savings_target:,.2f} left over.")
    elif net_remaining > 0:
        st.warning(f"⚠️ Budget Warning: You are saving ${net_remaining:,.2f}, which is short of your ${calculated_savings_target:,.2f} target. Try optimizing your optional expenses.")
    else:
        st.error("🚨 Critical Alert: Your monthly expenses exceed your income! You are currently operating in a financial deficit.")
        
    st.markdown('</div>', unsafe_allow_html=True)

# --- قسم التوقعات المستقبلية (Long-Term Wealth Projection) ---
st.divider()
st.markdown("<h2>📈 12-Month Wealth Compounding Forecast</h2>", unsafe_allow_html=True)

st.markdown('<div class="chart-box">', unsafe_allow_html=True)
# حساب التراكم المالي على مدار سنة كاملة
months = [f"Month {i}" for i in range(1, 13)]
monthly_savings_isolated = max(0, net_remaining)
cumulative_savings = np.cumsum([monthly_savings_isolated] * 12)

projection_df = pd.DataFrame({
    'Timeline': months,
    'Cumulative Wealth Base ($)': cumulative_savings
}).set_index('Timeline')

st.line_chart(projection_df, color="#10B981", use_container_width=True)
st.caption("🔮 This projection assumes monthly operational expenses and baseline income variables remain constant over the rolling 12-month sequence.")
st.markdown('</div>', unsafe_allow_html=True)