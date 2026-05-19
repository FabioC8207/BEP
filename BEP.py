import streamlit as str
import plotly.graph_objects as go
import numpy as np

# Configurazione della pagina (Titolo della scheda e Layout Largo)
str.set_page_config(page_title="Break-Even Point Lab", layout="wide")

# --- HEADER ---
str.title("📊 Break-Even Point Lab")
str.caption("Calcola il punto di pareggio della tua attività e visualizza l'andamento grafico in tempo reale.")
str.markdown("---")

# --- LAYOUT CON COLONNE ---
# Dividiamo la pagina in due colonne: input/risultati a sinistra, grafico a destra
col_input, col_grafico = str.columns([1, 2], gap="large")

with col_input:
    str.subheader("📁 Dati Finanziari")
    
    # Input numerici dell'utente
    fixed_costs = str.number_input("Costi Fissi Totali (€)", min_value=0.0, value=5000.0, step=500.0, help="Affitto, stipendi, software, ecc.")
    price_per_unit = str.number_input("Prezzo di Vendita Unitario (€)", min_value=0.0, value=50.0, step=5.0, help="Prezzo finale al cliente per singola unità.")
    variable_cost_per_unit = str.number_input("Costo Variabile Unitario (€)", min_value=0.0, value=20.0, step=2.0, help="Materie prime, spedizione, commissioni, ecc.")
    
    str.markdown("---")
    str.subheader("🏆 Risultati")
    
    # Calcolo del Margine di Contribuzione
    margin = price_per_unit - variable_cost_per_unit
    
    if margin > 0:
        # Calcolo del Break-Even Point (arrotondato per eccesso all'unità)
        bep_units = int(np.ceil(fixed_costs / margin)) if fixed_costs > 0 else 0
        bep_revenue = bep_units * price_per_unit
        
        # Box metriche accattivanti
        str.metric(label="Unità da vendere (BEP)", value=f"{bep_units:,} u".replace(",", "."))
        str.metric(label="Fatturato di Pareggio", value=f"€ {bep_revenue:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    else:
        str.error("Il prezzo di vendita deve essere superiore al costo variabile per raggiungere il pareggio!")
        bep_units = 0

with col_grafico:
    str.subheader("📈 Grafico di Break-Even")
    
    if margin > 0:
        # Generazione dei punti per il grafico (fino al doppio delle unità di BEP)
        max_units = bep_units * 2 if bep_units > 0 else 100
        # Creiamo un array di 100 punti per rendere le linee fluide
        x_units = np.linspace(0, max_units, 100)
        
        # Formule finanziarie per le linee
        y_fixed_costs = np.full_like(x_units, fixed_costs)
        y_total_costs = fixed_costs + (variable_cost_per_unit * x_units)
        y_revenue = price_per_unit * x_units
        
        # Creazione del grafico interattivo con Plotly
        fig = go.Figure()
        
        # Linea Costi Fissi
        fig.add_trace(go.Scatter(x=x_units, y=y_fixed_costs, name="Costi Fissi", 
                                 line=dict(color="#94a3b8", width=2, dash="dash")))
        
        # Linea Costi Totali
        fig.add_trace(go.Scatter(x=x_units, y=y_total_costs, name="Costi Totali", 
                                 line=dict(color="#ef4444", width=3)))
        
        # Linea Ricavi
        fig.add_trace(go.Scatter(x=x_units, y=y_revenue, name="Ricavi", 
                                 line=dict(color="#10b981", width=3)))
        
        # Punto di incrocio (BEP) evidenziato sul grafico
        if bep_units > 0:
            fig.add_trace(go.Scatter(x=[bep_units], y=[bep_revenue], name="Break-Even Point",
                                     mode="markers", marker=dict(color="#6366f1", size=12, symbol="circle")))
            
        # Personalizzazione del layout del grafico
        fig.update_layout(
            hovermode="x unified",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            margin=dict(l=20, r=20, t=60, b=20),
            height=450,
            xaxis=dict(title="Unità Vendute", gridcolor="#f1f5f9"),
            yaxis=dict(title="Valore (€)", gridcolor="#f1f5f9", tickformat=",.0f"),
            plot_bgcolor="white"
        )
        
        # Mostra il grafico nella colonna di destra
        str.plotly_chart(fig, use_container_width=True)
    else:
        str.info("Inserisci dati validi a sinistra per generare il grafico.")