import streamlit as st
import pandas as pd

from recommendation import create_user, recommend_products

st.set_page_config(
    page_title="Skin Insights",
    layout="wide",
    initial_sidebar_state="collapsed",
)

@st.cache_data
def load_data():
    return pd.read_csv("minimalist_skincare_final.csv")

skincare_df = load_data()


def text(value):
    return "" if pd.isna(value) else str(value)


def price(value):
    try:
        value = float(value)
        return f"₹{int(value)}" if value.is_integer() else f"₹{value:.0f}"
    except (ValueError, TypeError):
        return f"₹{text(value)}"


def match_percent(score):
    # Current scoring rules have a maximum of 110.
    # Change this if calculate_score() changes.
    MAX_POSSIBLE_SCORE = 110
    try:
        return max(0, min(100, round(float(score) / MAX_POSSIBLE_SCORE * 100)))
    except (ValueError, TypeError):
        return None


st.markdown("""
<style>
#MainMenu, header, footer {visibility:hidden;}
.stApp {background:#F7F6F2;}
.block-container {max-width:1280px; padding:22px 40px 50px;}

.nav {display:flex;justify-content:space-between;align-items:center;
      padding:8px 0 20px;border-bottom:1px solid #E5E2DC;margin-bottom:32px;}
.brand {font-size:29px;font-weight:700;color:#111;letter-spacing:-.6px;}
.brand-sub {font-size:13px;color:#77716A;margin-top:3px;}
.nav-right {font-size:13px;color:#4E7A5D;font-weight:600;}

.hero {background:#fff;border:1px solid #ECE8E1;border-radius:24px;
       min-height:390px;display:flex;align-items:stretch;overflow:hidden;
       margin-bottom:36px;box-shadow:0 8px 28px rgba(25,25,25,.045);}
.hero-copy {width:57%;padding:62px;display:flex;flex-direction:column;justify-content:center;}
.kicker {color:#4E7A5D;font-size:11px;font-weight:700;letter-spacing:2px;margin-bottom:15px;}
.hero-title {font-size:56px;line-height:1.03;font-weight:700;letter-spacing:-2px;color:#111;margin:0 0 20px;}
.hero-text {font-size:17px;line-height:1.75;color:#6D6963;max-width:570px;margin:0;}
.hero-image {width:43%;background:#F0EFEA;display:flex;align-items:center;justify-content:center;}
.hero-image img {width:100%;height:100%;object-fit:contain;padding:28px;}

.section-kicker {color:#4E7A5D;font-size:11px;font-weight:700;letter-spacing:1.8px;margin-bottom:7px;}
.section-title {font-size:31px;font-weight:700;letter-spacing:-.8px;color:#111;margin-bottom:7px;}
.section-text {font-size:15px;line-height:1.65;color:#706B65;margin-bottom:20px;}

.card {background:#fff;border:1px solid #E8E4DD;border-radius:20px;padding:28px;
       box-shadow:0 6px 22px rgba(25,25,25,.035);}
.card-title {font-size:21px;font-weight:700;color:#111;margin-bottom:5px;}
.card-sub {font-size:13px;color:#77716A;line-height:1.55;margin-bottom:18px;}
.step {display:flex;gap:12px;padding:10px 0;border-bottom:1px solid #F0EDE8;}
.step:last-child {border-bottom:0;}
.step-num {color:#4E7A5D;font-size:12px;font-weight:700;min-width:22px;}
.step-title {font-size:14px;font-weight:600;color:#222;}
.step-text {font-size:12px;color:#77716A;line-height:1.45;margin-top:2px;}

/* SELECTBOX */

div[data-testid="stSelectbox"] label {
    color: #000000 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

/* Selectbox outer box */
div[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border: 1px solid #DED9D1 !important;
    border-radius: 10px !important;
}

/* FORCE SELECTED VALUE BLACK */
div[data-testid="stSelectbox"] [data-baseweb="select"] > div > div {
    color: #000000 !important;
    background: #FFFFFF !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] > div > div > div {
    color: #000000 !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] span {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] input {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

/* Dropdown arrow */
div[data-testid="stSelectbox"] svg {
    color: #000000 !important;
    fill: #000000 !important;
}

/* Dropdown menu */
div[role="listbox"] {
    background: #FFFFFF !important;
}

div[role="option"] {
    color: #000000 !important;
    background: #FFFFFF !important;
}

div[role="option"] * {
    color: #000000 !important;
}


/* SLIDER */

div[data-testid="stSlider"] label {
    color: #000000 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

div[data-testid="stSlider"] label * {
    color: #000000 !important;
}

.results {margin:42px 0 22px;}
.product {background:#fff;border:1px solid #E8E4DD;border-radius:18px;overflow:hidden;
          box-shadow:0 6px 20px rgba(25,25,25,.035);height:100%;}
.product-image {height:255px;background:#F4F3EF;display:flex;align-items:center;justify-content:center;}
.product-image img {width:100%;height:100%;object-fit:contain;padding:22px;}
.product-body {padding:21px;}
.product-type {color:#4E7A5D;font-size:10px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;margin-bottom:7px;}
.product-name {font-size:19px;font-weight:700;line-height:1.25;color:#111;margin-bottom:9px;}
.product-price {font-size:18px;font-weight:700;color:#111;margin-bottom:11px;}
.badge {display:inline-block;background:#EAF2EC;color:#3F6C4B;border-radius:999px;
        padding:6px 10px;font-size:10px;font-weight:700;letter-spacing:.7px;margin-bottom:13px;}
.label {color:#77716A;font-size:10px;font-weight:700;letter-spacing:.9px;text-transform:uppercase;margin-bottom:6px;}
.ingredients {font-size:12px;line-height:1.55;color:#45413C;min-height:38px;margin-bottom:13px;}
.why {background:#F7F6F2;border-radius:10px;padding:12px;color:#5F5A54;font-size:12px;line-height:1.55;min-height:62px;}
.about {background:#fff;border:1px solid #E8E4DD;border-radius:20px;padding:32px;margin-top:42px;}
.footer {border-top:1px solid #E5E2DC;margin-top:45px;padding-top:20px;color:#88827A;font-size:12px;text-align:center;}

@media(max-width:900px){
.block-container{padding-left:20px;padding-right:20px;}
.hero{display:block;}
.hero-copy,.hero-image{width:100%;}
.hero-copy{padding:42px 30px;}
.hero-title{font-size:43px;}
.hero-image{height:300px;}
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="nav">
  <div><div class="brand">Skin Insights</div>
  <div class="brand-sub">Personalized Ingredient-Based Skincare</div></div>
  <div class="nav-right">Personalized Care</div>
</div>
""", unsafe_allow_html=True)

hero_url = text(skincare_df.iloc[0]["Image"]) if "Image" in skincare_df.columns and not skincare_df.empty else ""
hero_img = f'<img src="{hero_url}" alt="Featured product">' if hero_url else '<div>Featured skincare product</div>'

st.markdown(f"""
<div class="hero">
  <div class="hero-copy">
    <div class="kicker">SKIN INSIGHTS</div>
    <div class="hero-title">Find Your Perfect<br>Skincare Routine</div>
    <p class="hero-text">Personalized ingredient-based recommendations tailored to your skin type, primary concern, preferred product and budget.</p>
  </div>
  <div class="hero-image">{hero_img}</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="section-kicker">PERSONALIZED CARE</div>
<div class="section-title">Build Your Profile</div>
<div class="section-text">Tell us about your skin and preferences to find the products that best match your profile.</div>
""", unsafe_allow_html=True)

left, right = st.columns(2, gap="large")

with left:
    st.markdown('<div class="card"><div class="card-title">Your Skin Profile</div><div class="card-sub">Four inputs are passed to your existing recommendation engine.</div>', unsafe_allow_html=True)
    skin_type = st.selectbox("Skin Type", ["Oily", "Dry", "Combination", "Normal", "Sensitive"])
    concern = st.selectbox("Primary Concern", ["Acne", "Pigmentation", "Hydration", "Barrier Repair", "Fine Lines", "Oil Control", "Dullness"])
    product_type = st.selectbox("Preferred Product", ["Serum", "Cleanser", "Moisturizer", "Sunscreen", "Toner"])
    budget = st.slider("Maximum Budget", 100, 5000, 1000, 100)
    st.markdown(f'<div style="font-size:12px;color:#77716A;margin:2px 0 14px;">Maximum budget: <strong style="color:#222;">₹{budget}</strong></div>', unsafe_allow_html=True)
    generate = st.button("GENERATE RECOMMENDATIONS")
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown("""
    <div class="card">
      <div class="card-title">Recommendation Engine</div>
      <div class="card-sub">The interface collects your inputs and sends them to the recommendation functions you already tested.</div>
      <div class="step"><div class="step-num">01</div><div><div class="step-title">Skin type</div><div class="step-text">Matches the selected skin profile.</div></div></div>
      <div class="step"><div class="step-num">02</div><div><div class="step-title">Primary concern</div><div class="step-text">Uses the existing concern-to-ingredient mapping.</div></div></div>
      <div class="step"><div class="step-num">03</div><div><div class="step-title">Product preference</div><div class="step-text">Prioritizes the selected product type.</div></div></div>
      <div class="step"><div class="step-num">04</div><div><div class="step-title">Budget</div><div class="step-text">Uses your selected maximum budget.</div></div></div>
      <div class="step"><div class="step-num">05</div><div><div class="step-title">Weighted score</div><div class="step-text">Ranks products using recommend_products().</div></div></div>
    </div>
    """, unsafe_allow_html=True)

if generate:
    user = create_user(skin_type, concern, product_type, budget)
    recommendations = recommend_products(user, skincare_df)

    if recommendations is None or len(recommendations) == 0:
        st.markdown('<div class="about"><div class="card-title">No matching products found</div><div class="card-sub">Try another product type or a higher budget.</div></div>', unsafe_allow_html=True)
    else:
        top_products = recommendations.head(6)
        st.markdown('<div class="results"><div class="section-kicker">PERSONALIZED RESULTS</div><div class="section-title">Products Selected For You</div><div class="section-text">Ranked using the score returned by your recommendation engine.</div></div>', unsafe_allow_html=True)
        cols = st.columns(3, gap="large")

        for i, (_, product) in enumerate(top_products.iterrows()):
            with cols[i % 3]:
                img = text(product.get("Image", ""))
                image_html = f'<div class="product-image"><img src="{img}" alt="Product"></div>' if img else '<div class="product-image">Product image unavailable</div>'
                name = text(product.get("Product Name", "Product"))
                ptype = text(product.get("Product Type", "Skincare"))
                ingredients = text(product.get("Ingredients", "")) or "Ingredient information unavailable."
                if len(ingredients) > 160:
                    ingredients = ingredients[:157] + "..."
                description = text(product.get("Description", ""))
                why = text(product.get("Why Recommended", "")) or (description[:180] + "..." if len(description) > 180 else description) or "Selected based on your profile and recommendation score."
                match = match_percent(product.get("Score", None))
                badge = f'<div class="badge">{match}% MATCH</div>' if match is not None else ""

                st.markdown(f"""
                <div class="product">
                  {image_html}
                  <div class="product-body">
                    <div class="product-type">{ptype}</div>
                    <div class="product-name">{name}</div>
                    <div class="product-price">{price(product.get("Price", ""))}</div>
                    {badge}
                    <div class="label">Ingredients</div>
                    <div class="ingredients">{ingredients}</div>
                    <div class="why">{why}</div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

st.markdown("""
<div class="about">
  <div class="kicker">ABOUT THE PROJECT</div>
  <div class="section-title">Skin Insights</div>
  <div class="section-text" style="max-width:850px;margin-bottom:0;">Skin Insights is an ingredient-based skincare recommendation system. It uses skin type, primary concern, preferred product type and budget as inputs, then ranks products using the weighted scoring logic implemented in the recommendation engine.</div>
</div>
<div class="footer">© 2026 Skin Insights</div>
""", unsafe_allow_html=True)
