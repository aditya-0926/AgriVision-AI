import streamlit as st
import random


def show_home():

    st.markdown("""
    <div class="hero-card">
        <h1>🌱 AgriVision AI</h1>
        <h2>Protect Crops. Increase Yield. Empower Farmers.</h2>
        <p>
        A smart agriculture decision-support platform combining disease detection,
        weather intelligence, AI advisory, reports, analytics and farmer guidance.
        </p>
    </div>
    """, unsafe_allow_html=True)
    b1, b2, b3 = st.columns(3)

    with b1:
        st.button("🔍 Start Detection")

    with b2:
        st.button("📊 View Analytics")

    with b3:
        st.button("🤖 AI Advisor")
    c1, c2, c3, c4 = st.columns(4)

    c1.metric("🌾 Disease Classes", "38")
    c2.metric("📷 Training Images", "43,444")
    c3.metric("🎯 Accuracy", "88.78%")
    c4.metric("🤖 AI Advisor", "Active")

    st.markdown("## 🚀 Core Platform Modules")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="feature-card">
            <h3>🔍 Disease Detection</h3>
            <p>Upload or capture leaf images and detect crop diseases using deep learning.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="feature-card">
            <h3>🌦 Weather Intelligence</h3>
            <p>Use live temperature and humidity to predict disease risk.</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="feature-card">
            <h3>🤖 AI Agronomist</h3>
            <p>Ask crop-related questions and get farmer-friendly advice.</p>
        </div>
        """, unsafe_allow_html=True)

    d, e, f = st.columns(3)

    with d:
        st.markdown("""
        <div class="feature-card">
            <h3>📄 Reports</h3>
            <p>Download diagnosis reports with symptoms, treatment and prevention steps.</p>
        </div>
        """, unsafe_allow_html=True)

    with e:
        st.markdown("""
        <div class="feature-card">
            <h3>📊 Analytics</h3>
            <p>Track disease history, confidence trends and crop health insights.</p>
        </div>
        """, unsafe_allow_html=True)

    with f:
        st.markdown("""
        <div class="feature-card">
            <h3>🌾 Farmer Support</h3>
            <p>Get market price intelligence, scheme suggestions and financial impact.</p>
        </div>
        """, unsafe_allow_html=True)

    tips = [
        "Avoid overwatering during humid weather.",
        "Inspect leaves weekly for early disease symptoms.",
        "Use certified disease-free seeds.",
        "Improve air circulation by proper spacing.",
        "Rotate crops to reduce soil-borne diseases."
    ]

    st.markdown("## 💡 AI Farming Tip")
    st.info(random.choice(tips))

    st.markdown("""
    <div class="footer">
        AgriVision AI v6 | Smart Agriculture Monitoring Platform
    </div>
    """, unsafe_allow_html=True)