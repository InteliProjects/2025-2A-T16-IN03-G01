import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --- Page setup ---
st.set_page_config(page_title="OnTrack Dashboard", layout="wide")

# --- Session state ---
if "df" not in st.session_state:
    st.session_state.df = None

# --- Title ---
st.markdown("<h1 style='text-align: center;'>🚀 OnTrack</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center; color: gray;'>Predictive Maintenance Dashboard</h3>", unsafe_allow_html=True)
st.markdown("---")

# --- File uploader ---
uploaded_file = st.file_uploader("📂 Upload your model output CSV", type=["csv"], help="Upload a CSV with prediction results.")
if uploaded_file:
    try:
        st.session_state.df = pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"Error reading CSV: {e}")

df = st.session_state.df

# --- Check if DataFrame exists ---
if df is not None and 'ASSET CODE' in df.columns and 'Prediction' in df.columns:
    # Process columns
    df['Prediction'] = df['Prediction'].map({1: 'True', 0: 'False'})
    rename_dict = {
        'ASSET CODE': 'Vehicle License Plate',
        'MODEL TYPE DESCRIPTION': 'Model',
        'Prediction': 'Will this vehicle require maintenance in the next 2000km?',
        'MOST FREQUENT PRODUCT': 'Most Probable Product for Next Maintenance',
        'Probability': 'Probability (%)'
    }
    df = df.rename(columns=rename_dict)
    if 'Probability (%)' in df.columns:
        df['Probability (%)'] = (df['Probability (%)'] * 100).round(1)

    # --- Navigation bar ---
    st.markdown("### Navigation")
    col1, col2 = st.columns([3, 2])
    with col1:
        page = st.radio("Go to:", ["Overview & Confidence", "Vehicle Models", "Products"], horizontal=True)
    with col2:
        search_text = st.text_input("🔍 Search by Vehicle License Plate")

    if search_text:
        df = df[df["Vehicle License Plate"].astype(str).str.contains(search_text, case=False, na=False)]

    # --- OVERVIEW PAGE ---
    if page == "Overview & Confidence":
        st.markdown("## 🚦 Overview & Confidence")

        # --- Summary metrics ---
        total_vehicles = len(df)
        true_count = (df['Will this vehicle require maintenance in the next 2000km?'] == 'True').sum()
        false_count = (df['Will this vehicle require maintenance in the next 2000km?'] == 'False').sum()
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Vehicles", total_vehicles)
        col2.metric("Predicted Maintenance (True)", true_count)
        col3.metric("No Maintenance Predicted (False)", false_count)

        st.markdown("### 📋 Data Preview")
        n = st.slider("Número de linhas a mostrar", 5, len(df), 20)
        st.dataframe(df.head(n), use_container_width=True)

        # --- Charts ---
        st.markdown("### 📊 Prediction Distribution")
        counts = df['Will this vehicle require maintenance in the next 2000km?'].value_counts()
        fig_pie = go.Figure(data=[go.Pie(
            labels=counts.index.tolist(),
            values=counts.values.tolist(),
            hole=0.3,
            marker_colors=['#51cf66', '#ff6b6b'],
            textinfo='percent+label'
        )])
        fig_pie.update_layout(title="Model Predictions (True vs False)")
        st.plotly_chart(fig_pie, use_container_width=True)

        if 'Probability (%)' in df.columns:
            st.markdown("### 🎯 Confidence Level of Model Predictions")
            fig_conf = px.histogram(
                df,
                x='Probability (%)',
                nbins=20,
                color='Will this vehicle require maintenance in the next 2000km?',
                color_discrete_map={'True': '#51cf66', 'False': '#ff6b6b'},
                opacity=0.8
            )
            fig_conf.update_layout(
                title="Model Confidence Distribution",
                xaxis_title="Predicted Probability (%)",
                yaxis_title="Number of Vehicles",
                height=500
            )
            st.plotly_chart(fig_conf, use_container_width=True)

    # --- VEHICLE MODELS PAGE ---
    elif page == "Vehicle Models":
        st.markdown("## 🚛 Vehicle Models Analysis")
        true_df = df[df['Will this vehicle require maintenance in the next 2000km?'] == 'True']
        false_df = df[df['Will this vehicle require maintenance in the next 2000km?'] == 'False']

        if not true_df.empty:
            st.markdown("### ✅ Top Models Requiring Maintenance")
            model_true = true_df['Model'].value_counts().head(10).reset_index()
            model_true.columns = ['Model', 'Count']
            fig_true = px.bar(model_true, x='Model', y='Count', text='Count', color_discrete_sequence=['#51cf66'])
            fig_true.update_traces(textposition='outside')
            fig_true.update_layout(xaxis_tickangle=-45, height=500)
            st.plotly_chart(fig_true, use_container_width=True)

        if not false_df.empty:
            st.markdown("### ❌ Top Models Without Maintenance Predicted")
            model_false = false_df['Model'].value_counts().head(10).reset_index()
            model_false.columns = ['Model', 'Count']
            fig_false = px.bar(model_false, x='Model', y='Count', text='Count', color_discrete_sequence=['#ff6b6b'])
            fig_false.update_traces(textposition='outside')
            fig_false.update_layout(xaxis_tickangle=-45, height=500)
            st.plotly_chart(fig_false, use_container_width=True)

    # --- PRODUCTS PAGE ---
    elif page == "Products":
        st.markdown("## 🔧 Product Analysis")
        true_products = df[df['Will this vehicle require maintenance in the next 2000km?'] == 'True']

        if not true_products.empty:
            st.markdown("### Most Frequent Products in True Predictions")
            product_counts = true_products['Most Probable Product for Next Maintenance'].value_counts().head(10).reset_index()
            product_counts.columns = ['Product', 'Count']
            fig_prod_true = px.bar(
                product_counts, x='Product', y='Count', text='Count',
                color_discrete_sequence=["#df4cec"]
            )
            fig_prod_true.update_traces(textposition='outside')
            fig_prod_true.update_layout(xaxis_tickangle=-45, height=500)
            st.plotly_chart(fig_prod_true, use_container_width=True)

        st.markdown("### Comparison: True vs False Predictions per Product")
        comp_df = df.groupby(['Most Probable Product for Next Maintenance','Will this vehicle require maintenance in the next 2000km?']).size().reset_index(name='Count')
        top_products = df['Most Probable Product for Next Maintenance'].value_counts().head(10).index
        comp_df = comp_df[comp_df['Most Probable Product for Next Maintenance'].isin(top_products)]
        fig_prod_comp = px.bar(
            comp_df, x='Most Probable Product for Next Maintenance', y='Count',
            color='Will this vehicle require maintenance in the next 2000km?',
            barmode='group', text='Count',
            color_discrete_map={'True': '#51cf66', 'False': '#ff6b6b'}
        )
        fig_prod_comp.update_traces(textposition='outside')
        fig_prod_comp.update_layout(
            xaxis_tickangle=-45,
            height=500,
            title="🔍 Product Breakdown by Prediction Type"
        )
        st.plotly_chart(fig_prod_comp, use_container_width=True)

else:
    st.info("📤 Upload your CSV to start visualizing predictions.")