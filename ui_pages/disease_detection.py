import streamlit as st
from PIL import Image
from services.market_service import get_market_price
from models.model_loader import load_model
from services.scheme_recommender import recommend_schemes
from services.disease_detector import predict_disease
from services.language_service import get_voice_code, get_voice_text
from services.voice_service import generate_voice
from services.report_service import generate_pdf
from services.weather_service import get_weather
from services.ai_agronomist import ask_agri_expert

from weather_engine import calculate_risk

from data.disease_data import disease_info
from data.advisory_data import yield_impact

# ======================================
# CLASS NAMES
# ======================================

CLASS_NAMES = [
     'Apple___Apple_scab',
     'Apple___Black_rot',
     'Apple___Cedar_apple_rust',
     'Apple___healthy',
     'Blueberry___healthy',
     'Cherry_(including_sour)___Powdery_mildew',
     'Cherry_(including_sour)___healthy', 
     'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot', 
     'Corn_(maize)___Common_rust_', 
     'Corn_(maize)___Northern_Leaf_Blight', 
     'Corn_(maize)___healthy', 
     'Grape___Black_rot', 
     'Grape___Esca_(Black_Measles)', 
     'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 
     'Grape___healthy', 
     'Orange___Haunglongbing_(Citrus_greening)', 
     'Peach___Bacterial_spot', 
     'Peach___healthy', 
     'Pepper,_bell___Bacterial_spot', 
     'Pepper,_bell___healthy', 
     'Potato___Early_blight', 
     'Potato___Late_blight', 
     'Potato___healthy',
     'Raspberry___healthy',
     'Soybean___healthy',
     'Squash___Powdery_mildew',
     'Strawberry___Leaf_scorch', 
     'Strawberry___healthy', 
     'Tomato___Bacterial_spot', 
     'Tomato___Early_blight', 
     'Tomato___Late_blight', 
     'Tomato___Leaf_Mold', 
     'Tomato___Septoria_leaf_spot', 
     'Tomato___Spider_mites Two-spotted_spider_mite',
     'Tomato___Target_Spot', 
     'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 
     'Tomato___Tomato_mosaic_virus', 
     'Tomato___healthy'
]

# ======================================
# PAGE
# ======================================

def show_detection():

    st.title("🔍 Disease Detection Center")

    risk = "LOW"
    temperature = 30
    humidity = 70
    rainfall = 20

    language = st.selectbox(
        "🌐 Farmer Language",
        ["English", "Hindi", "Marathi"],
        key="farmer_language"
    )
    st.title("🔍 Disease Detection Center")

    if "history" not in st.session_state:
        st.session_state.history = []

    # ==============================
    # IMAGE INPUT
    # ==============================

    col1, col2 = st.columns(2)

    with col1:
        uploaded_file = st.file_uploader(
            "📁 Upload Leaf Image",
            type=["jpg", "jpeg", "png"]
        )

    with col2:
        camera_image = None

        if uploaded_file is None:
            camera_image = st.camera_input(
                "📸 Capture Leaf Image"
            )

    image_source = None

    if uploaded_file:
        image_source = uploaded_file

    elif camera_image:
        image_source = camera_image

    # ==============================
    # PREDICTION
    # ==============================

    if image_source:

        image = Image.open(image_source)

        left, right = st.columns([1,1])

        with left:
            st.image(
                image,
                caption="Uploaded Leaf",
                use_container_width=True
            )

        model = load_model()

        disease, confidence = predict_disease(
            image,
            model,
            CLASS_NAMES
        )

        confidence = float(confidence)

        severity = int(confidence)

        if severity >= 80:
            severity_label = "🔴 Severe"
            action = "Immediate treatment required"

        elif severity >= 50:
            severity_label = "🟡 Moderate"
            action = "Monitor closely and apply treatment if symptoms spread"

        else:
            severity_label = "🟢 Mild"
            action = "Observe and recheck after 2-3 days"

        # ==============================
        # HEALTH SCORE
        # ==============================

        if "healthy" in disease.lower():
            health_score = 95
        else:
            health_score = max(
                20,
                int(100 - confidence * 0.6)
            )

        st.markdown("---")

        display_name = (
            disease.replace("___", " - ")
                .replace("_", " ")
        )

        with right:

            st.markdown(f"""
            <div class="result-card">
                <h2>🌿 Detected Disease</h2>
                <h1>{display_name}</h1>
                <p>AI model completed crop health diagnosis successfully.</p>
            </div>
            """, unsafe_allow_html=True)

        k1, k2, k3, k4 = st.columns(4)

        st.subheader(
            "📊 Disease Severity"
        )

        st.progress(severity)

        s1, s2 = st.columns(2)

        s1.metric("Estimated Severity", f"{severity}%")
        s2.metric("Severity Level", severity_label)

        st.warning(f"Recommended Action: {action}")

        with k1:
            st.metric("🎯 Confidence", f"{confidence:.2f}%")

        with k2:
            st.metric("🌱 Health Score", f"{health_score}/100")

        with k3:
            st.metric(
                "⚠ Risk Level",
                "High" if health_score < 50 else "Low"
            )

        with k4:
            st.metric(
                "📌 Crop Status",
                "Healthy" if "healthy" in disease.lower() else "Infected"
            )
        st.subheader("🧠 Disease Severity Estimator")

        

        if confidence > 80:

            action = (
                "🚨 Immediate Treatment Required"
            )

        elif confidence > 60:

            action = (
                "⚠ Monitor Closely"
            )

        else:

            action = (
                "✅ Observe and Recheck"
            )

        st.warning(
            f"Recommended Action: {action}"
        )
        
        # ==============================
        # SAVE HISTORY
        # ==============================

        current_record = {
            "Disease": disease,
            "Confidence": round(
                confidence,
                2
            )
        }

        st.session_state.history.append(
            current_record
        )

        display_name = (
            disease.replace("___", " - ")
                .replace("_", " ")
        )

        st.success(
            f"Detected Disease: {display_name}"
        )

        st.markdown("---")
        
        st.markdown("""
        <div style="
        background:white;
        padding:20px;
        border-radius:20px;
        box-shadow:0 8px 25px rgba(0,0,0,0.08);
        margin-top:20px;
        margin-bottom:20px;
        ">
        <h2>📋 AI Diagnosis Summary</h2>

        <ul>
        <li>🌱 Crop Health Score Evaluated</li>
        <li>🦠 Disease Classification Completed</li>
        <li>⚠ Risk Assessment Generated</li>
        <li>💊 Treatment Recommendations Prepared</li>
        <li>🤖 AI Agronomist Available</li>
        </ul>

        </div>
        """, unsafe_allow_html=True)
        # ==============================
        # DISEASE REPORT
        # ==============================

        if disease in disease_info:

            info = disease_info[disease]

            tabs = st.tabs([
                "🔍 Diagnosis",
                "📖 Disease Report",
                "🌦 Weather Risk",
                "🤖 AI Advisor",
                "📄 Export & Support"
            ])

            with tabs[0]:

                st.subheader("🔍 AI Diagnosis Summary")

                st.markdown(f"""
                <div class="result-card">
                    <h2>🌿 Detected Disease</h2>
                    <h1>{display_name}</h1>
                    <p>AI model completed crop health diagnosis successfully.</p>
                </div>
                """, unsafe_allow_html=True)

                c1, c2, c3, c4 = st.columns(4)

                c1.metric("🎯 Confidence", f"{confidence:.2f}%")
                c2.metric("🌱 Health Score", f"{health_score}/100")
                c3.metric("🧠 Severity", severity_label)
                c4.metric("📌 Status", "Healthy" if "healthy" in disease.lower() else "Infected")

                st.progress(severity)

                st.warning(f"Recommended Action: {action}")


            with tabs[1]:

                st.subheader("📖 Disease Report")

                st.write(info["description"])

                st.markdown("### ⚠ Symptoms")
                for symptom in info.get("symptoms", []):
                    st.write(f"• {symptom}")

                st.markdown("### 💊 Treatment")
                for treatment in info.get("treatment", []):
                    st.write(f"✅ {treatment}")

                st.markdown("### 🛡 Prevention")
                for prevention in info.get("prevention", []):
                    st.write(f"🌱 {prevention}")


            with tabs[2]:

                st.subheader("🌦 Weather Intelligence")

                city = st.text_input(
                    "Farm Location",
                    value="Nagpur",
                    key="weather_city"
                )

                if city:
                    try:
                        weather = get_weather(city)

                        if "main" in weather:
                            temperature = weather["main"]["temp"]
                            humidity = weather["main"]["humidity"]
                            rainfall = 20

                            risk = calculate_risk(
                                temperature,
                                humidity,
                                rainfall
                            )

                            w1, w2, w3 = st.columns(3)

                            w1.metric("🌡 Temperature", f"{temperature}°C")
                            w2.metric("💧 Humidity", f"{humidity}%")
                            w3.metric("⚠ Disease Risk", risk)

                    except Exception as e:
                        st.warning(f"Weather API Error: {e}")


            with tabs[3]:

                st.subheader("📄 Export & Farmer Support")

                pdf_file = generate_pdf(
                    disease,
                    confidence,
                    info
                )

                st.download_button(
                    label="📄 Download Disease Report",
                    data=pdf_file,
                    file_name="AgriVision_Report.pdf",
                    mime="application/pdf"
                )

                st.markdown("### 🔊 Voice Advisory")

                voice_text = get_voice_text(
                    language,
                    display_name
                )

                audio_file = generate_voice(
                    voice_text,
                    get_voice_code(language)
                )

                st.audio(audio_file)

                st.markdown("### 🌾 Farm Advisory")

                if disease in yield_impact:
                    impact = yield_impact[disease]

                    loss = impact["loss_percent"]
                    cost = impact["treatment_cost"]
                    savings = loss * 500

                    a, b, c = st.columns(3)

                    a.metric("Yield Loss Risk", f"{loss}%")
                    b.metric("Treatment Cost", f"₹{cost}")
                    c.metric("Potential Savings", f"₹{savings}")
                else:
                    st.info("Yield impact data not available.")
        #-----------------------------
        # AI Crop Doctor Chat
        #-----------------------------
        st.markdown("---")
        st.subheader("💬 AI Crop Doctor Chat")

        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []

        for role, message in st.session_state.chat_history:
            with st.chat_message(role):
                st.write(message)

        user_msg = st.chat_input("Ask the AI Crop Doctor...")

        if user_msg:
            st.session_state.chat_history.append(("user", user_msg))

            with st.chat_message("user"):
                st.write(user_msg)

            with st.spinner("AI Crop Doctor is thinking..."):
                bot_reply = ask_agri_expert(
                    disease,
                    user_msg,
                    info,
                    language
                )

            st.session_state.chat_history.append(("assistant", bot_reply))

            with st.chat_message("assistant"):
                st.write(bot_reply)
        #-----------------------------
        # FOOTER
        # -----------------------------       
            st.markdown("---")

            st.caption(
                "AgriVision AI v5 | Smart Agriculture Monitoring Platform | Built with TensorFlow + Gemini AI"
            )