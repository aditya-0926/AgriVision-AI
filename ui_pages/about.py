import streamlit as st


def show_about():

    st.markdown("""
    <div class="hero-card">
        <h1>ℹ️ About AgriVision AI</h1>
        <p>
        AgriVision AI is a smart agriculture decision-support platform
        designed to help farmers detect crop diseases, understand risks,
        and take timely action.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="about-card">
        <h2>🌾 Problem Statement</h2>
        <p>
        Farmers often identify crop diseases late, which leads to yield loss,
        higher treatment cost, and reduced income. Many farmers also lack
        instant access to expert agricultural guidance.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="about-card">
        <h2>💡 Our Solution</h2>
        <p>
        AgriVision AI uses deep learning to detect plant diseases from leaf
        images and provides symptoms, treatment, prevention, weather risk,
        voice guidance, PDF reports, and AI-powered farmer advisory.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## 🛠 Technology Stack")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("AI Model", "TensorFlow")
    c2.metric("Frontend", "Streamlit")
    c3.metric("AI Advisor", "Gemini")
    c4.metric("Weather", "OpenWeather")

    st.markdown("---")

    st.markdown("## 🚀 Key Impact")

    a, b, c = st.columns(3)

    with a:
        st.success("✅ Early Disease Detection")

    with b:
        st.success("✅ Reduced Crop Loss")

    with c:
        st.success("✅ Better Farmer Decisions")

    st.markdown("""
    <div class="about-card">
        <h2>🎯 Future Vision</h2>
        <p>
        AgriVision AI can be extended with IoT sensors, drone-based crop
        monitoring, satellite data, government scheme recommendation,
        market intelligence, and mobile app support.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="footer">
        AgriVision AI v6 | Built with TensorFlow, Streamlit, Gemini AI and OpenWeather
    </div>
    """, unsafe_allow_html=True)