import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


def show_analytics():

    st.title("📊 Smart Agriculture Analytics Dashboard")

    if "history" not in st.session_state or len(st.session_state.history) == 0:
        st.info("No prediction data available yet. Run a disease scan first.")
        return

    df = pd.DataFrame(st.session_state.history)

    total_scans = len(df)
    avg_confidence = df["Confidence"].mean()
    disease_types = df["Disease"].nunique()

    healthy_count = len(
        df[df["Disease"].str.contains("healthy", case=False)]
    )

    infected_count = total_scans - healthy_count
    top_disease = df["Disease"].value_counts().idxmax()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("🔍 Total Scans", total_scans)
    c2.metric("🎯 Avg Confidence", f"{avg_confidence:.2f}%")
    c3.metric("🦠 Disease Types", disease_types)
    c4.metric("🌱 Healthy Scans", healthy_count)

    st.markdown("---")

    left, right = st.columns(2)

    with left:
        st.subheader("🦠 Disease Frequency")

        disease_count = df["Disease"].value_counts()

        fig, ax = plt.subplots()
        ax.bar(disease_count.index, disease_count.values)
        ax.set_ylabel("Count")
        ax.set_xlabel("Disease")
        plt.xticks(rotation=90)
        plt.tight_layout()

        st.pyplot(fig)

    with right:
        st.subheader("🌱 Healthy vs Infected")

        fig2, ax2 = plt.subplots()
        ax2.pie(
            [healthy_count, infected_count],
            labels=["Healthy", "Infected"],
            autopct="%1.1f%%"
        )

        st.pyplot(fig2)

    st.markdown("---")

    st.subheader("📈 Confidence Trend")

    fig3, ax3 = plt.subplots()
    ax3.plot(df["Confidence"].values, marker="o")
    ax3.set_ylabel("Confidence %")
    ax3.set_xlabel("Scan Number")
    ax3.set_ylim(0, 100)

    st.pyplot(fig3)

    st.markdown("---")

    st.subheader("📋 Prediction History")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("🧠 AI Insight Summary")

    st.success(
        f"""
        Total scans completed: {total_scans}.  
        Most detected condition: {top_disease}.  
        Average confidence: {avg_confidence:.2f}%.  
        Healthy scans: {healthy_count}.  
        Infected scans: {infected_count}.
        """
    )

    st.markdown("""
    <div class="footer">
        AgriVision AI v6 | Analytics Dashboard
    </div>
    """, unsafe_allow_html=True)