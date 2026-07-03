import streamlit as st 
import joblib 
import pandas as pd
import numpy as np 



model = joblib.load('LinearRegression_model.pkl') 
scaler = joblib.load('scaler.pkl')  
columns = joblib.load('columns.pkl')   
st.set_page_config(page_title ="House price prediction ", page_icon = "🏠",layout= 'wide')

st.title('🏠smart house price predictor')  
st.markdown('predict the estimated selling price a house using a machine learning model by abhay solanki😊')   


st.divider() 
col1,col2 = st.columns(2) 

with col1:
    st.subheader('🏠 property details')
    area = st.number_input(
        "area (sq.ft)",
        min_value=500,
        max_value=20000,
        value =5000,
        step = 100
    ) 
    bedrooms = st.number_input(
        'bedrooms',
        min_value = 1,
        max_value =10,
        value = 3
    )
    bathrooms = st.number_input(
        'bathrooms',
        min_value = 1,
        max_value = 10,
        value = 2

    )
    stories = st.number_input(
        'stories',
        min_value = 1,
        max_value =5,
        value = 2
    )
    parking = st.number_input(
        'parking',
        min_value =0,
        max_value =5,
        value = 1
    )
with col2:
    st.subheader('💫additional feature') 
    mainroad = st.selectbox('main_road',['Yes','No'])
    guestroom = st.selectbox('guestroom',['Yes','No'])
    basement = st.selectbox('basement',['Yes','No'])
    hotwater = st.selectbox('hotwater',['Yes','No'])
    airconditioning = st.selectbox('air conditioning',['Yes','No']) 
    prefarea= st.selectbox('preferred area',['Yes','No']) 
    furnished = st.selectbox('furnished status',['Furnished','Semi-furnished','Unfurnished'])
st.divider() 



if st.button('🚨prediction house price',
             use_container_width =True):
    area_per_room = area/ bedrooms if bedrooms > 0 else area 

    input_df = pd.DataFrame({  

    "area": [area],
        "bedrooms": [bedrooms],
        "bathrooms": [bathrooms],
        "stories": [stories],
        "parking": [parking],
        "area_per_room": [area_per_room],
        "mainroad_yes": [1 if mainroad == "Yes" else 0],
        "guestroom_yes": [1 if guestroom == "Yes" else 0],
        "basement_yes": [1 if basement == "Yes" else 0],
        "hotwaterheating_yes": [1 if hotwater == "Yes" else 0],
        "airconditioning_yes": [1 if airconditioning == "Yes" else 0],
        "prefarea_yes": [1 if prefarea == "Yes" else 0],
        "furnishingstatus_semi-furnished": [1 if furnished == "Semi-furnished" else 0],
        "furnishingstatus_unfurnished": [1 if furnished == "Unfurnished" else 0]
    })
    input_df = input_df.reindex(columns=columns, fill_value=0)


    input_scaled = scaler.transform(input_df)

   
    prediction = model.predict(input_scaled)[0]

    
    st.success("Prediction Completed Successfully!")

    st.metric(
        label="🏠 Estimated House Price",
        value=f"₹ {prediction:,.0f}"
    )

           

    st.success("Prediction Completed Successfully!")
