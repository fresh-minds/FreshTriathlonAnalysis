import streamlit as st
import pandas as pd

st.title("Triathlon Uitslagen Analyse")

uploaded_file = st.file_uploader("Upload een Excel- of CSV-bestand", type=["xlsx", "xls", "csv"])
if uploaded_file:
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)
    st.write("Voorbeeld van data:", df.head())
    # Filters
    if 'Jaar' in df.columns:
        jaar = st.selectbox("Selecteer jaar", sorted(df['Jaar'].unique()))
        df = df[df['Jaar'] == jaar]
    filter_cols = []
    if 'Continent' in df.columns:
        continent = st.selectbox("Selecteer continent", sorted(df['Continent'].unique()))
        df = df[df['Continent'] == continent]
        filter_cols.append('Continent')
    st.write("Gefilterde data:", df)
    # Eenvoudige grafiek
    if 'Tijd' in df.columns:
        st.line_chart(df['Tijd'])
    st.bar_chart(df.select_dtypes(include='number'))
    # Vraag stellen
    vraag = st.text_input("Stel een vraag over de data (bijv. gemiddelde tijd per jaar, aantal deelnemers per continent)")
    if vraag:
        if "gemiddelde tijd" in vraag.lower() and 'Tijd' in df.columns:
            st.write("Gemiddelde tijd:", df['Tijd'].mean())
        elif "aantal deelnemers" in vraag.lower():
            st.write("Aantal deelnemers:", len(df))
        elif "per continent" in vraag.lower() and 'Continent' in df.columns:
            st.bar_chart(df.groupby('Continent').size())
        elif "per jaar" in vraag.lower() and 'Jaar' in df.columns:
            st.bar_chart(df.groupby('Jaar').size())
        else:
            st.info("Sorry, deze vraag wordt nog niet ondersteund.")
    # Kolomselectie voor grafiek
    num_cols = df.select_dtypes(include='number').columns.tolist()
    if num_cols:
        kolom = st.selectbox("Kies een kolom voor een grafiek", num_cols)
        st.line_chart(df[kolom])
else:
    st.info("Upload een Excel-bestand om te starten.")
