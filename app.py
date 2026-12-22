import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# 1. PAGE CONFIGURATION
st.set_page_config(
    page_title="MobileIQ | Smart Price Prediction",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. CUSTOM WEBSITE DESIGN
st.markdown("""
<style>
.stApp { background: #f5f7fc; color: #172554; }
#MainMenu { visibility: hidden; }
.hero {
    background: linear-gradient(120deg, #101d45, #174ea6, #2563eb);
    padding: 45px 35px; border-radius: 22px; color: white; margin-bottom: 28px;
}
.hero h1 { font-size: 42px; font-weight: 800; color: white; margin-bottom: 10px; }
.hero p { font-size: 17px; color: #dbeafe; }
.section-heading {
    font-size: 23px; font-weight: 750; color: #172554;
    margin-top: 20px; margin-bottom: 15px;
}
.prediction-card {
    background: linear-gradient(135deg, #dbeafe, #eff6ff);
    padding: 30px; border-radius: 18px; border: 1px solid #bfdbfe;
    text-align: center; margin-top: 20px;
}
.prediction-card h1 { color: #1d4ed8; font-size: 38px; }
.stButton > button, .stFormSubmitButton > button {
    background: linear-gradient(90deg, #1d4ed8, #2563eb);
    color: white; border: none; border-radius: 10px; height: 50px;
    font-size: 16px; font-weight: 700; width: 100%;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    background: #1e40af; color: white; border: none;
}
div[data-baseweb="input"] { border-radius: 9px; }
div[data-testid="stMetric"] {
    background: white; border-radius: 12px; padding: 15px; border: 1px solid #e2e8f0;
}
.footer { text-align: center; color: #64748b; padding: 25px; font-size: 13px; }
</style>
""", unsafe_allow_html=True)


# 3. LOAD TRAINED MODEL
@st.cache_resource
def load_model():
    model_file = Path(__file__).parent / "mobile_price_model.pkl"
    return joblib.load(model_file)


try:
    model = load_model()
except Exception as e:
    st.error("Model loading failed. Details below:")
    st.exception(e)
    st.stop()


# 4. SIDEBAR
with st.sidebar:
    st.markdown("## 📱 MobileIQ")
    st.caption("INTELLIGENT PRICE ANALYSIS")
    st.divider()
    st.markdown("### Navigation")
    page = st.radio("Select Page", ["Price Prediction", "About Project"])
    st.divider()
    st.markdown("### Price Categories")
    st.markdown("🟢 **Low**\n\n🔵 **Medium**\n\n🟠 **High**\n\n🔴 **Very High**")
    st.divider()
    st.caption("Powered by Random Forest ML")


# 5. PRICE PREDICTION PAGE
if page == "Price Prediction":

    st.markdown("""
<div class="hero">
<h1>Smart Mobile Price Prediction</h1>
<p>Discover the estimated price category of a smartphone using intelligent Machine Learning technology.</p>
<p>Explore specifications. Analyse performance. Predict smarter.</p>
</div>
""", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("Technology", "Machine Learning")
    c2.metric("Algorithm", "Random Forest")
    c3.metric("Prediction Classes", "4 Categories")

    st.divider()
    st.markdown('<div class="section-heading">📋 Smartphone Specifications</div>',
                unsafe_allow_html=True)
    st.write("Enter the smartphone details below to estimate its price category.")

    with st.form("mobile_prediction_form"):

        st.markdown("### 🔋 Battery & Performance")
        col1, col2, col3 = st.columns(3)
        with col1:
            battery = st.number_input("Battery Power (mAh)", min_value=1, value=4000)
        with col2:
            ram = st.number_input("RAM (MB)", min_value=1, value=6000)
        with col3:
            processor = st.number_input("Processor Speed (GHz)", min_value=0.1,
                                        value=2.4, step=0.1)

        st.divider()
        st.markdown("### 💾 Storage & Camera")
        col4, col5 = st.columns(2)
        with col4:
            memory = st.number_input("Internal Memory", min_value=1, value=128)
        with col5:
            camera = st.number_input("Camera Resolution", min_value=0, value=48)

        st.divider()
        st.markdown("### 📺 Display Specifications")
        col6, col7 = st.columns(2)
        with col6:
            height = st.number_input("Screen Height (pixels)", min_value=1, value=1600)
        with col7:
            width = st.number_input("Screen Width (pixels)", min_value=1, value=720)

        st.divider()
        st.markdown("### 📶 Network Connectivity")
        col8, col9 = st.columns(2)
        with col8:
            four_g = st.selectbox("4G Connectivity", [1, 0],
                                  format_func=lambda x: "Yes" if x == 1 else "No")
        with col9:
            five_g = st.selectbox("5G Connectivity", [1, 0],
                                  format_func=lambda x: "Yes" if x == 1 else "No")

        st.divider()
        submitted = st.form_submit_button("🚀  Predict Mobile Price Category",
                                          use_container_width=True)

    if submitted:
        new_mobile = pd.DataFrame({
            "Battery_Power": [battery],
            "RAM": [ram],
            "Internal_Memory": [memory],
            "Screen_Height": [height],
            "Screen_Width": [width],
            "Camera": [camera],
            "Processor_Speed": [processor],
            "4G": [four_g],
            "5G": [five_g]
        })

        try:
            prediction = int(model.predict(new_mobile)[0])
            categories = {0: "Low", 1: "Medium", 2: "High", 3: "Very High"}

            if prediction not in categories:
                st.error("Unexpected prediction returned by the model.")
            else:
                category = categories[prediction]
                st.balloons()
                st.markdown(f"""
<div class="prediction-card">
<h3 style="color:#334155;">YOUR PREDICTION RESULT</h3>
<h1>{category}</h1>
<p style="color:#475569;">Estimated Smartphone Price Category</p>
<h3 style="color:#1e40af;">Class {prediction}</h3>
</div>
""", unsafe_allow_html=True)
                st.success("Mobile price category predicted successfully!")

                st.markdown("### 📊 Prediction Summary")
                r1, r2 = st.columns(2)
                r1.metric("Predicted Category", category)
                r2.metric("Numeric Class", prediction)

                st.info("This application predicts a price category, "
                        "not an exact selling price.")

        except Exception as e:
            st.error(f"Prediction error: {e}")


# 6. ABOUT PAGE
else:
    st.markdown("""
<div class="hero">
<h1>About MobileIQ</h1>
<p>Machine Learning based smartphone price category prediction.</p>
</div>
""", unsafe_allow_html=True)

    st.markdown("### 🎯 Project Objective")
    st.write("MobileIQ is a Machine Learning application designed to predict "
             "smartphone price categories based on hardware specifications "
             "and network features.")

    st.markdown("### 🤖 Machine Learning Algorithm")
    st.write("Random Forest Classifier is used to learn patterns from smartphone "
             "specifications and predict one of four price categories.")

    st.markdown("### 📊 Price Classification")
    st.table(pd.DataFrame({
        "Class": [0, 1, 2, 3],
        "Price Category": ["Low", "Medium", "High", "Very High"]
    }))

    st.markdown("### 🛠️ Technologies Used")
    st.markdown("- Python\n- Pandas\n- Scikit-learn\n- Random Forest Classifier\n"
                "- Streamlit\n- Joblib")


# 7. FOOTER
st.markdown("---")
st.markdown("""
<div class="footer">
<h3>📱 MobileIQ</h3>
Smart Mobile Price Prediction System
<br><br>
Built with Python, Machine Learning and Streamlit
<br>
© 2026 MobileIQ | Academic Machine Learning Project
</div>
""", unsafe_allow_html=True)
