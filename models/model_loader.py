import streamlit as st
import tensorflow as tf

@st.cache_resource
def load_model():
    return tf.keras.models.load_model(
        "crop_disease_model.h5"
    )