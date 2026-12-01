# Crop Recommendation System

## Project Description
The Crop Recommendation System is a machine learning application that recommends suitable crops based on soil nutrients and weather conditions.

## Features
- Accepts Nitrogen, Phosphorus and Potassium values.
- Accepts temperature and humidity.
- Accepts soil pH and rainfall.
- Predicts a suitable crop using a trained machine learning model.
- Displays the crop recommendation through a Gradio interface.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Gradio
- Joblib

## Project Files
- app.py – Application source code.
- Model/crop_model.pkl – Trained machine learning model.
- Crop_Recommendation.ipynb – Model training notebook.
- Dataset – Dataset folder.
- Screenshots – Application screenshots.

## How to Run
1. Install the required libraries:
   `py -m pip install gradio numpy joblib scikit-learn`
2. Open the project folder in the terminal.
3. Run:
   `py app.py`
4. Open http://127.0.0.1:7860 in a browser.

## Conclusion
The project uses machine learning to recommend suitable crops based on soil and weather conditions. It provides a simple interface for users to obtain crop recommendations.
