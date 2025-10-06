import streamlit as st
import requests

st.set_page_config(page_title="Prediksi Obesitas", layout="centered")

st.title("Prediksi Tingkat Obesitas")
st.markdown("Isi form di bawah ini untuk memprediksi tingkat obesitas berdasarkan data pribadi Anda.")

# Form Input
with st.form("obesity_form"):
    gender = st.selectbox("Gender", ["Male", "Female"])
    age = st.number_input("Age", min_value=1, max_value=100, value=30)
    height = st.number_input("Height", min_value=1.0, max_value=2.5, value=1.70)
    weight = st.number_input("Weight", min_value=30.0, max_value=200.0, value=70.0)
    family_history = st.selectbox("Family History with Overweight", ["yes", "no"])
    favc = st.selectbox("Frequent Consumption of High Caloric Food (FAVC)", ["yes", "no"])
    fcvc = st.number_input("Frequency of Vegetables Consumption (FCVC)", value=2.0, step=0.01)
    ncp = st.number_input("Number of Meals (NCP)", value=3.0, step=0.01)
    caec = st.selectbox("Consumption of Food Between Meals (CAEC)", ["no", "Sometimes", "Frequently", "Always"])
    smoke = st.selectbox("SMOKE", ["yes", "no"])
    ch2o = st.number_input("Daily Water Intake (CH2O)", value=1.5, step=0.01)
    scc = st.selectbox("Calories Monitoring (SCC)", ["yes", "no"])
    faf = st.number_input("Physical Activity Frequency (FAF)", value=1.0, step=0.01)
    tue = st.number_input("Time Using Technology Devices (TUE)", value=1.0, step=0.01)
    calc = st.selectbox("Alcohol Consumption (CALC)", ["no", "Sometimes", "Frequently", "Always"])
    mtrans = st.selectbox("Transportation Used (MTRANS)", ["Automobile", "Bike", "Motorbike", "Public_Transportation", "Walking"])

    submitted = st.form_submit_button("Prediksi")

if submitted:
    # Buat payload
    input_data = {
        "Gender": gender,
        "Age": age,
        "Height": height,
        "Weight": weight,
        "family_history_with_overweight": family_history,
        "FAVC": favc,
        "FCVC": fcvc,
        "NCP": ncp,
        "CAEC": caec,
        "SMOKE": smoke,
        "CH2O": ch2o,
        "SCC": scc,
        "FAF": faf,
        "TUE": tue,
        "CALC": calc,
        "MTRANS": mtrans
    }

    # Kirim request ke FastAPI
    try:
        response = requests.post("http://127.0.0.1:8501/predict", json=input_data)
        if response.status_code == 200:
            result = response.json()
            st.success(f"Hasil Prediksi: **{result['prediction_label']}**")
            st.info(f"(Kode Kategori: {result['prediction_code']})")
        else:
            st.error(f"Gagal memproses prediksi. Kode: {response.status_code}")
    except requests.exceptions.ConnectionError:
        st.error("Tidak dapat terhubung ke backend FastAPI. Pastikan FastAPI sedang berjalan di port 8501.")