# -*- coding: utf-8 -*-
"""
Created on Sat Sep 27 14:08:54 2025

@author: venka
"""

import numpy as np
import streamlit as st
from streamlit_option_menu import option_menu
import pickle


diabetis_model = pickle.load(open('trained_model.sav', 'rb'))
heart_disease__model = pickle.load(open('heart_disease_model.sav', 'rb'))
parkinsons_model = pickle.load(open('parkinsons_model.sav', 'rb'))

with st.sidebar:
    selected=option_menu('multiple disease prediction system',[
        'diabetis prediction',
        'heart disease prediction',
        'parkinsons prediction'],
        icons=['capsule', 'heart-pulse', 'person'],
        default_index=0)#this parameter is basically what page opens first when loading website
    
if selected=='diabetis prediction':
    st.title('Diabetis Prediction Using ML')
    pregnancies=st.text_input('enter pregnancies')
    glucose=st.text_input('enter glucose')
    bloodpressure=st.text_input('enter bloodpressure')
    skinthickness=st.text_input('enter skinthickness')
    insulin=st.text_input('enter insulin')
    bmi=st.text_input('enter bmi')
    diabetispredegreefunc=st.text_input('enter diabetispredegreefunc')
    age=st.text_input('enter age')
    
    diab_diagnosis=''
    
    if(st.button('diabetis test result')):
        diab_prediction=diabetis_model.predict([[pregnancies,glucose,bloodpressure,skinthickness,insulin,bmi,diabetispredegreefunc,age]])
        #this double square brackets is cause so model will unserstand it is list just see it again if required
        if diab_prediction[0]==0:
            diab_diagnosis='the person is safe'
        else:
            diab_diagnosis='the person is diabetic'
    st.success(diab_diagnosis)
    
    
if selected=='heart disease prediction':
    st.title('Heart Disease Prediction Using ML')
    age=st.text_input('enter age')
    sex=st.text_input('enter sex')
    chest_pain_type=st.text_input('enter chest pain type')
    serum_colestrol=st.text_input('enter serm colestrol')
    fasting_blood_pressure=st.text_input('enter fasting blood pressure')
    resting_electrocardiographic=st.text_input('enter resting electrocardiographic')
    maximum_heart_rate=st.text_input('enter maximum heart rate')
    exercise_induced_angina=st.text_input('enter exercise induced angina')
    oldpeak=st.text_input('enter oldpeak')
    slope=st.text_input('enter peak')
    slope_peak=st.text_input('enter slope peak')
    major_vesels=st.text_input('enter major vessels')
    thal=st.text_input('enter thal')
    
    heart_pred=''
    if(st.button('heart disease result')):
        model_prediction=heart_disease__model.predict([[age,sex,chest_pain_type,serum_colestrol,fasting_blood_pressure,resting_electrocardiographic,maximum_heart_rate,exercise_induced_angina,oldpeak,slope,slope_peak,major_vesels,thal]])
        if(model_prediction[0]==0):
            heart_pred='he is safe'
        else:
            heart_pred='he has heart disease'
    st.success(heart_pred)
    
if selected=='parkinsons prediction':
    st.title('Parkinsons Prediction Using ML')
    
    fo = st.text_input('Enter MDVP:Fo(Hz)')  # Average vocal fundamental frequency
    fhi = st.text_input('Enter MDVP:Fhi(Hz)')  # Maximum vocal fundamental frequency
    flo = st.text_input('Enter MDVP:Flo(Hz)')  # Minimum vocal fundamental frequency
    jitter_percent = st.text_input('Enter MDVP:Jitter(%)')
    jitter_abs = st.text_input('Enter MDVP:Jitter(Abs)')
    rap = st.text_input('Enter MDVP:RAP')
    ppq = st.text_input('Enter MDVP:PPQ')
    ddp = st.text_input('Enter Jitter:DDP')
    shimmer = st.text_input('Enter MDVP:Shimmer')
    shimmer_db = st.text_input('Enter MDVP:Shimmer(dB)')
    apq3 = st.text_input('Enter Shimmer:APQ3')
    apq5 = st.text_input('Enter Shimmer:APQ5')
    apq = st.text_input('Enter MDVP:APQ')
    dda = st.text_input('Enter Shimmer:DDA')
    nhr = st.text_input('Enter NHR')
    hnr = st.text_input('Enter HNR')
    rpde = st.text_input('Enter RPDE')
    dfa = st.text_input('Enter DFA')
    spread1 = st.text_input('Enter spread1')
    spread2 = st.text_input('Enter spread2')
    d2 = st.text_input('Enter D2')
    ppe = st.text_input('Enter PPE')
    
    parkinsons_diagnosis = ''
    
    if st.button('Parkinsons Test Result'):
        parkinsons_prediction = parkinsons_model.predict([[fo, fhi, flo, jitter_percent, jitter_abs, rap, ppq, ddp,
                                                           shimmer, shimmer_db, apq3, apq5, apq, dda, nhr, hnr,
                                                           rpde, dfa, spread1, spread2, d2, ppe]])
        if parkinsons_prediction[0] == 0:
            parkinsons_diagnosis = 'The person is healthy (no Parkinson’s)'
        else:
            parkinsons_diagnosis = 'The person has Parkinson’s disease'
    
    st.success(parkinsons_diagnosis)

    
    
    