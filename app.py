
import gradio as gr
import numpy as np
import joblib

# Load the trained crop recommendation model
model = joblib.load("Model/crop_model.pkl")

# Crop prediction function
def recommend_crop(N, P, K, temperature, humidity, ph, rainfall):

    values = np.array([[N, P, K, temperature, humidity, ph, rainfall]])

    result = model.predict(values)

    return "Recommended Crop: " + str(result[0])

# Create Gradio application
app = gr.Interface(
    fn=recommend_crop,
    inputs=[
        gr.Number(label="Nitrogen"),
        gr.Number(label="Phosphorus"),
        gr.Number(label="Potassium"),
        gr.Number(label="Temperature"),
        gr.Number(label="Humidity"),
        gr.Number(label="Soil pH"),
        gr.Number(label="Rainfall")
    ],
    outputs=gr.Textbox(label="Crop Recommendation"),
    title="Crop Recommendation System",
    description="Enter soil and weather details to get a crop recommendation."
)

# Launch application
app.launch()
