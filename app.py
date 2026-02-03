import gradio as gr
import pickle
import pandas as pd
import numpy as np

with open("best_model.pkl", "rb") as file:
    model = pickle.load(file)

def predict_price(
    Brand,
    Year,
    Engine_Size,
    Fuel_Type,
    Transmission,
    Mileage,
    Condition,
    Model
):
    input_data = pd.DataFrame({
        "Brand": [Brand],
        "Year": [Year],
        "Engine Size": [Engine_Size],
        "Fuel Type": [Fuel_Type],
        "Transmission": [Transmission],
        "Mileage": [Mileage],
        "Condition": [Condition],
        "Model": [Model],
    })

    print(input_data)

    prediction = model.predict(input_data)[0]
    return f"Estimated Car Price: ${np.round(prediction, 2)}"


inputs = [
    gr.Textbox(label="Brand"),
    gr.Number(label="Year"),
    gr.Number(label="Engine Size"),
    gr.Dropdown(["Petrol", "Diesel", "Electric", "Hybrid"], label="Fuel Type"),
    gr.Dropdown(["Manual", "Automatic"], label="Transmission"),
    gr.Number(label="Mileage"),
    gr.Dropdown(["New", "Used"], label="Condition"),
    gr.Textbox(label="Model"),
]

app = gr.Interface(
    fn=predict_price,
    inputs=inputs,
    outputs=gr.Textbox(label="Predicted Price"),
    title="Car Price Prediction",
    description="Enter the details of the car to predict its price."
)

app.launch()
