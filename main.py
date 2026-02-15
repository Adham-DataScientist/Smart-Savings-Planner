import streamlit as st
import plotly.express as px
import pandas as pd

# 1. إعداد الصفحة
st.set_page_config(page_title="Savings Planner AI", page_icon="💰")

# --- القائمة الجانبية (Sidebar) ---
with st.sidebar:
    st.subheader("صمم بواسطة أدهم 🚀")
    st.header("👤 بياناتك المالية")
    income = st.number_input("راتبك الشهري ($)", min_value=0, value=5000)
    save_percent = st.slider("نسبة الادخار المستهدفة (%)", 0, 100, 20)
    
    st.divider()
    st.subheader("🏠 تفاصيل المصاريف")
    rent = st.number_input("السكن / الإيجار ($)", value=1000)
    food = st.number_input("الأكل والمصاريف اليومية ($)", value=800)
    fun = st.number_input("الترفيه والخروجات ($)", value=500)
    
    st.divider()
    saving_goal = st.text_input("ما هو هدفك؟", placeholder="مثلاً: شراء سيارة")
    

# --- الصفحة الرئيسية ---
st.title("💰 Smart Savings Planner")

# عرض الهدف بشكل شيك
if saving_goal:
    st.success(f"🎯 هدفك المالي: {saving_goal}")

# 2. الحسابات المنطقية
savings_amount = income * (save_percent / 100)
total_essentials = rent + food + fun
other_expenses = income - (savings_amount + total_essentials)

# 3. عرض النتائج السريعة (Metrics)
col1, col2, col3 = st.columns(3)
col1.metric("الادخار الشهري", f"${savings_amount:,.0f}")
col2.metric("إجمالي المصاريف", f"${total_essentials + max(0, other_expenses):,.0f}")
col3.metric("الادخار السنوي", f"${savings_amount * 12:,.0f}")

st.divider()

# 4. الرسم البياني لتوزيع المصاريف
st.markdown("### 📊 تحليل ميزانيتك")

# تجهيز البيانات للرسم البياني
data = {
    "التصنيف": ["الادخار", "السكن", "الأكل", "الترفيه", "أخرى"],
    "المبلغ": [savings_amount, rent, food, fun, max(0, other_expenses)]
}
df_chart = pd.DataFrame(data)

# رسم الدائرة (Donut Chart)
fig = px.pie(df_chart, values='المبلغ', names='التصنيف', 
             hole=0.5, 
             color_discrete_sequence=px.colors.qualitative.Pastel)

st.plotly_chart(fig, use_container_width=True)

# 5. حاسبة الوصول للهدف
st.divider()
st.markdown("### ⏳ حاسبة وقت الوصول")
goal_price = st.number_input(f"كم سعر {saving_goal if saving_goal else 'هذا الهدف'}؟ ($)", min_value=0, value=10000)

if savings_amount > 0:
    months_needed = goal_price / savings_amount
    st.info(f"ستحتاج إلى **{int(months_needed)}** شهر لتحقيق هذا الهدف بإذن الله.")
else:
    st.warning("ارفع نسبة الادخار عشان نحسبلك هتوصل لهدفك إمتى!")