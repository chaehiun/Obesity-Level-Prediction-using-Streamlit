import uvicorn
from fastapi import FastAPI
from obesity import ObesityInput
import pandas as pd
import pickle

# Load model pipeline
with open('model_obesitas_xgb.pkl', 'rb') as file:
    model = pickle.load(file)

app = FastAPI(
    title="Obesity Classification API",
    description="API untuk prediksi tingkat obesitas berdasarkan input pengguna.",
    version="1.0"
)

# Endpoint predict
@app.post('/predict')
def predict(data: ObesityInput):
    input_dict = data.dict()

    # Langsung ubah input menjadi DataFrame tanpa encoding manual
    input_df = pd.DataFrame([input_dict])

    # Prediksi menggunakan pipeline model
    prediction = model.predict(input_df)

    # Mapping kode hasil prediksi ke label obesitas
    target_labels = {
        0: 'Insufficient_Weight',
        1: 'Normal_Weight',
        2: 'Obesity_Type_I',
        3: 'Obesity_Type_II',
        4: 'Obesity_Type_III',
        5: 'Overweight_Level_I',
        6: 'Overweight_Level_II'
    }

    predicted_label = target_labels[int(prediction[0])]

    return {
        'prediction_code': int(prediction[0]),
        'prediction_label': predicted_label
    }

# Jalankan server jika file ini dijalankan langsung
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8501, reload=True)