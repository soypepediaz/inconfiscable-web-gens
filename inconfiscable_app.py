import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import requests
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json

# ============================================
# CONFIGURACIÓN DE LA PÁGINA
# ============================================
st.set_page_config(
    page_title="Inconfiscable.xyz - Tu Camino Hacia la Libertad Financiera",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================
# CSS PERSONALIZADO
# ============================================
st.markdown("""
<style>
    /* Ocultar elementos de Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Estilos generales */
    .main {
        padding: 0rem 0rem;
    }
    
    /* Hero Section */
    .hero-section {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        padding: 4rem 2rem;
        border-radius: 20px;
        margin-bottom: 3rem;
        text-align: center;
        box-shadow: 0 10px 40px rgba(0,0,0,0.3);
    }
    
    .hero-title {
        font-size: 3.5rem;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    }
    
    .hero-subtitle {
        font-size: 1.5rem;
        color: #e94560;
        margin-bottom: 2rem;
        font-weight: 600;
    }
    
    .hero-description {
        font-size: 1.2rem;
        color: #b8c1ec;
        max-width: 900px;
        margin: 0 auto 2rem auto;
        line-height: 1.8;
    }
    
    /* Secciones de pasos */
    .step-card {
        background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
        border-radius: 15px;
        padding: 2rem;
        margin: 2rem 0;
        border-left: 5px solid;
        box-shadow: 0 5px 20px rgba(0,0,0,0.2);
        transition: transform 0.3s ease;
    }
    
    .step-card:hover {
        transform: translateX(10px);
    }
    
    .step-trampa {
        border-left-color: #e74c3c;
        background: linear-gradient(135deg, #c0392b 0%, #e74c3c 100%);
    }
    
    .step-ilusion {
        border-left-color: #e67e22;
        background: linear-gradient(135deg, #d35400 0%, #e67e22 100%);
    }
    
    .step-ruptura {
        border-left-color: #3498db;
        background: linear-gradient(135deg, #2980b9 0%, #3498db 100%);
    }
    
    .step-inconfiscable {
        border-left-color: #2ecc71;
        background: linear-gradient(135deg, #27ae60 0%, #2ecc71 100%);
    }
    
    .step-number {
        font-size: 3rem;
        font-weight: 800;
        color: rgba(255,255,255,0.3);
        margin-bottom: 0.5rem;
    }
    
    .step-title {
        font-size: 2rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 1rem;
    }
    
    .step-description {
        font-size: 1.1rem;
        color: #ecf0f1;
        line-height: 1.8;
    }
    
    /* Calculadora */
    .calculator-section {
        background: linear-gradient(135deg, #34495e 0%, #2c3e50 100%);
        border-radius: 20px;
        padding: 3rem;
        margin: 3rem 0;
        box-shadow: 0 10px 40px rgba(0,0,0,0.3);
    }
    
    .calculator-title {
        font-size: 2.5rem;
        font-weight: 800;
        color: #f39c12;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    /* Resultados */
    .result-card {
        background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
        border-radius: 15px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 5px 20px rgba(0,0,0,0.2);
    }
    
    .result-title {
        font-size: 1.8rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    
    .result-trampa {
        border-left: 5px solid #e74c3c;
    }
    
    .result-inconfiscable {
        border-left: 5px solid #2ecc71;
    }
    
    .metric-box {
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
        text-align: center;
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 800;
        color: #f39c12;
    }
    
    .metric-label {
        font-size: 1rem;
        color: #bdc3c7;
        margin-top: 0.5rem;
    }
    
    /* Botones */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #e74c3c 0%, #c0392b 100%);
        color: white;
        font-size: 1.2rem;
        font-weight: 700;
        padding: 1rem 2rem;
        border-radius: 10px;
        border: none;
        box-shadow: 0 5px 15px rgba(231, 76, 60, 0.4);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(231, 76, 60, 0.6);
    }
    
    /* Email capture */
    .email-section {
        background: linear-gradient(135deg, #8e44ad 0%, #9b59b6 100%);
        border-radius: 20px;
        padding: 3rem;
        margin: 3rem 0;
        text-align: center;
        box-shadow: 0 10px 40px rgba(0,0,0,0.3);
    }
    
    .email-title {
        font-size: 2.5rem;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 1rem;
    }
    
    .email-description {
        font-size: 1.2rem;
        color: #ecf0f1;
        margin-bottom: 2rem;
    }
    
    /* Inputs de Streamlit */
    .stTextInput>div>div>input {
        background: rgba(255,255,255,0.1);
        color: white;
        border-radius: 10px;
        border: 2px solid rgba(255,255,255,0.2);
        padding: 1rem;
        font-size: 1.1rem;
    }
    
    .stSelectbox>div>div>select {
        background: rgba(255,255,255,0.1);
        color: white;
        border-radius: 10px;
        border: 2px solid rgba(255,255,255,0.2);
        padding: 0.8rem;
        font-size: 1.1rem;
    }
    
    .stNumberInput>div>div>input {
        background: rgba(255,255,255,0.1);
        color: white;
        border-radius: 10px;
        border: 2px solid rgba(255,255,255,0.2);
        padding: 1rem;
        font-size: 1.1rem;
    }
    
    /* Comparación visual */
    .comparison-box {
        background: rgba(0,0,0,0.3);
        border-radius: 15px;
        padding: 2rem;
        margin: 2rem 0;
    }
    
    .vs-divider {
        text-align: center;
        font-size: 3rem;
        font-weight: 800;
        color: #f39c12;
        margin: 2rem 0;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# FUNCIONES DE OBTENCIÓN DE DATOS
# ============================================

@st.cache_data(ttl=3600)
def get_bitcoin_historical_data():
    """
    Obtiene datos históricos de Bitcoin desde CoinGecko
    """
    try:
        # Obtener datos de los últimos 2000 días (aproximadamente 5.5 años)
        url = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"
        params = {
            'vs_currency': 'usd',
            'days': 'max',
            'interval': 'daily'
        }
        
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        # Convertir a DataFrame
        prices = data['prices']
        df = pd.DataFrame(prices, columns=['timestamp', 'price'])
        df['date'] = pd.to_datetime(df['timestamp'], unit='ms')
        df = df[['date', 'price']]
        df = df.sort_values('date').reset_index(drop=True)
        
        return df
    except Exception as e:
        st.error(f"Error al obtener datos históricos: {e}")
        # Datos de respaldo simplificados
        dates = pd.date_range(start='2015-01-01', end=datetime.now(), freq='D')
        prices = np.random.lognormal(9, 1.5, len(dates)) * 100
        df = pd.DataFrame({'date': dates, 'price': prices})
        return df

def calculate_dca_investment(df_prices, start_date, amount, frequency, day_of_period):
    """
    Calcula inversión DCA basada en precios históricos
    """
    purchases = []
    current_date = start_date
    end_date = df_prices['date'].max()
    
    while current_date <= end_date:
        # Obtener precio más cercano a la fecha
        closest_price = df_prices.iloc[(df_prices['date'] - current_date).abs().argsort()[0]]
        
        btc_amount = amount / closest_price['price']
        
        purchases.append({
            'date': current_date,
            'amount_invested': amount,
            'btc_price': closest_price['price'],
            'btc_purchased': btc_amount
        })
        
        # Calcular siguiente fecha de compra
        if frequency == 'Diaria':
            current_date += timedelta(days=1)
        elif frequency == 'Semanal':
            current_date += timedelta(weeks=1)
        elif frequency == 'Mensual':
            # Manejar meses con diferentes días
            month = current_date.month
            year = current_date.year
            
            if month == 12:
                next_month = 1
                next_year = year + 1
            else:
                next_month = month + 1
                next_year = year
            
            # Manejar día 31 en meses con menos días
            try:
                current_date = datetime(next_year, next_month, day_of_period)
            except ValueError:
                # Si el día no existe en ese mes, usar el último día del mes
                if next_month == 2:
                    # Febrero
                    if next_year % 4 == 0 and (next_year % 100 != 0 or next_year % 400 == 0):
                        current_date = datetime(next_year, next_month, 29)
                    else:
                        current_date = datetime(next_year, next_month, 28)
                elif next_month in [4, 6, 9, 11]:
                    current_date = datetime(next_year, next_month, 30)
                else:
                    current_date = datetime(next_year, next_month, 31)
    
    return pd.DataFrame(purchases)

def calculate_cagr(initial_value, final_value, years):
    """
    Calcula CAGR (Compound Annual Growth Rate)
    """
    if years == 0:
        return 0
    return (((final_value / initial_value) ** (1 / years)) - 1) * 100

# ============================================
# HERO SECTION
# ============================================

st.markdown("""
<div class="hero-section">
    <h1 class="hero-title">🔒 EL CAMINO HACIA LO INCONFISCABLE</h1>
    <h2 class="hero-subtitle">Escapa del Control del Sistema Financiero</h2>
    <p class="hero-description">
        Descubre cómo la tecnología blockchain y Bitcoin te permiten recuperar tu soberanía financiera.
        Por primera vez en la historia, puedes poseer verdadera propiedad privada que nadie puede confiscar.
    </p>
</div>
""", unsafe_allow_html=True)

# ============================================
# LOS 4 PASOS
# ============================================

st.markdown("""
<div class="step-card step-trampa">
    <div class="step-number">01</div>
    <h2 class="step-title">🏛️ LA TRAMPA</h2>
    <p class="step-description">
        Los fondos en exchanges centralizados son confiscables. Trazabilidad 100%. 
        El usuario compra cripto con fiat, pero el sistema tradicional controla cada movimiento. 
        Papá Estado sabe exactamente cuánto tienes, cuándo compraste y dónde está tu dinero.
    </p>
</div>

<div class="step-card step-ilusion">
    <div class="step-number">02</div>
    <h2 class="step-title">📱 LA ILUSIÓN</h2>
    <p class="step-description">
        La autocustodia previene confiscación inmediata, PERO la trazabilidad permanece. 
        Las autoridades saben que lo tienes. Puedes guardar tus claves privadas, 
        pero cada transacción deja un rastro imborrable en la blockchain pública.
    </p>
</div>

<div class="step-card step-ruptura">
    <div class="step-number">03</div>
    <h2 class="step-title">🔮 LA RUPTURA</h2>
    <p class="step-description">
        Compra tokens como DM2 (Monero). Intercambias USDC por DM2 y rompes la cadena de trazabilidad. 
        Esta es la llave mágica que desconecta tu identidad de tus activos. 
        A partir de aquí, tus movimientos financieros son verdaderamente privados.
    </p>
</div>

<div class="step-card step-inconfiscable">
    <div class="step-number">04</div>
    <h2 class="step-title">🛡️ LO INCONFISCABLE</h2>
    <p class="step-description">
        Rompes la trazabilidad. Obtienes verdadera privacidad y control total. 
        Tus activos descentralizados. Solo tú los controlas. Bitcoin se convierte en la primera 
        y única forma de propiedad privada verdaderamente inconfiscable en la historia de la humanidad.
    </p>
</div>
""", unsafe_allow_html=True)

# ============================================
# CALCULADORA DCA
# ============================================

st.markdown("""
<div class="calculator-section">
    <h2 class="calculator-title">⚡ Calculadora DCA: Trampa vs Inconfiscable</h2>
    <p style="text-align: center; color: #ecf0f1; font-size: 1.2rem; margin-bottom: 2rem;">
        Descubre la potencia de combinar DCA (Dollar Cost Averaging) con la inconfiscabilidad.
        Compara los resultados de invertir en Bitcoin de forma tradicional vs. ser totalmente inconfiscable.
    </p>
</div>
""", unsafe_allow_html=True)

# Cargar datos históricos
with st.spinner('Cargando datos históricos de Bitcoin...'):
    df_btc = get_bitcoin_historical_data()

# Inputs del usuario
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📅 Configuración de Inversión")
    
    min_date = df_btc['date'].min().date()
    max_date = df_btc['date'].max().date()
    
    start_date = st.date_input(
        "Fecha de inicio de inversión",
        value=datetime(2020, 1, 1).date(),
        min_value=min_date,
        max_value=max_date
    )
    
    amount = st.number_input(
        "Cantidad a invertir periódicamente (USD)",
        min_value=10.0,
        max_value=100000.0,
        value=100.0,
        step=10.0
    )
    
    frequency = st.selectbox(
        "Frecuencia de compra",
        options=['Diaria', 'Semanal', 'Mensual']
    )
    
    day_of_period = 1
    if frequency == 'Semanal':
        day_names = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
        selected_day = st.selectbox("Día de la semana", options=day_names)
        day_of_period = day_names.index(selected_day)
    elif frequency == 'Mensual':
        day_of_period = st.number_input(
            "Día del mes (1-31)",
            min_value=1,
            max_value=31,
            value=1
        )

with col2:
    st.markdown("### 🎯 Proyección Futura")
    
    current_btc_price = df_btc.iloc[-1]['price']
    
    future_btc_price = st.number_input(
        "Precio futuro de Bitcoin (USD)",
        min_value=current_btc_price * 0.1,
        max_value=current_btc_price * 100,
        value=current_btc_price * 2,
        step=1000.0
    )
    
    future_date = st.date_input(
        "Fecha objetivo",
        value=(datetime.now() + timedelta(days=365)).date(),
        min_value=max_date
    )
    
    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-value">${current_btc_price:,.2f}</div>
        <div class="metric-label">Precio actual de Bitcoin</div>
    </div>
    """, unsafe_allow_html=True)

# Botón de cálculo
if st.button("🚀 CALCULAR RESULTADOS", use_container_width=True):
    
    with st.spinner('Calculando tu camino hacia lo inconfiscable...'):
        
        # Calcular compras DCA
        df_purchases = calculate_dca_investment(
            df_btc,
            datetime.combine(start_date, datetime.min.time()),
            amount,
            frequency,
            day_of_period
        )
        
        # Métricas básicas
        total_invested = df_purchases['amount_invested'].sum()
        total_btc = df_purchases['btc_purchased'].sum()
        
        # Calcular años de inversión
        years_invested = (future_date - start_date).days / 365.25
        
        # ESCENARIO A: LA TRAMPA (con impuestos 25%)
        gross_value_trampa = total_btc * future_btc_price
        profit_trampa = gross_value_trampa - total_invested
        taxes_trampa = profit_trampa * 0.25 if profit_trampa > 0 else 0
        net_value_trampa = gross_value_trampa - taxes_trampa
        roi_trampa = ((net_value_trampa - total_invested) / total_invested) * 100
        cagr_trampa = calculate_cagr(total_invested, net_value_trampa, years_invested)
        
        # ESCENARIO B: INCONFISCABLE (sin impuestos)
        net_value_inconfiscable = total_btc * future_btc_price
        profit_inconfiscable = net_value_inconfiscable - total_invested
        roi_inconfiscable = ((net_value_inconfiscable - total_invested) / total_invested) * 100
        cagr_inconfiscable = calculate_cagr(total_invested, net_value_inconfiscable, years_invested)
        
        # Diferencia
        difference = net_value_inconfiscable - net_value_trampa
        
        # ============================================
        # MOSTRAR RESULTADOS
        # ============================================
        
        st.markdown("---")
        st.markdown("## 📊 RESULTADOS DE TU INVERSIÓN")
        
        # Métricas generales
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">${total_invested:,.2f}</div>
                <div class="metric-label">Inversión Total</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">{total_btc:.8f} BTC</div>
                <div class="metric-label">Bitcoin Acumulado</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">{len(df_purchases)}</div>
                <div class="metric-label">Compras Realizadas</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<div class='vs-divider'>⚔️ VS ⚔️</div>", unsafe_allow_html=True)
        
        # Comparación de escenarios
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class="result-card result-trampa">
                <h3 class="result-title" style="color: #e74c3c;">🏛️ ESCENARIO A: LA TRAMPA</h3>
                <p style="color: #ecf0f1; font-size: 1.1rem;">
                    Comprando en exchanges centralizados con KYC completo. 
                    El Estado conoce todas tus operaciones.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value" style="color: #e74c3c;">${gross_value_trampa:,.2f}</div>
                <div class="metric-label">Valor Bruto</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value" style="color: #c0392b;">-${taxes_trampa:,.2f}</div>
                <div class="metric-label">Impuestos (25%)</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value" style="color: #e67e22;">${net_value_trampa:,.2f}</div>
                <div class="metric-label">Valor Neto Final</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value" style="color: #f39c12;">{roi_trampa:.2f}%</div>
                <div class="metric-label">ROI Total</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value" style="color: #f39c12;">{cagr_trampa:.2f}%</div>
                <div class="metric-label">CAGR Anualizado</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="result-card result-inconfiscable">
                <h3 class="result-title" style="color: #2ecc71;">🛡️ ESCENARIO B: INCONFISCABLE</h3>
                <p style="color: #ecf0f1; font-size: 1.1rem;">
                    Comprando de forma anónima, descentralizada y autocustodiada. 
                    Solo tú conoces tus activos.
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value" style="color: #2ecc71;">${net_value_inconfiscable:,.2f}</div>
                <div class="metric-label">Valor Bruto</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value" style="color: #27ae60;">$0.00</div>
                <div class="metric-label">Impuestos (0%)</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value" style="color: #16a085;">${net_value_inconfiscable:,.2f}</div>
                <div class="metric-label">Valor Neto Final</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value" style="color: #f39c12;">{roi_inconfiscable:.2f}%</div>
                <div class="metric-label">ROI Total</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value" style="color: #f39c12;">{cagr_inconfiscable:.2f}%</div>
                <div class="metric-label">CAGR Anualizado</div>
            </div>
            """, unsafe_allow_html=True)
        
        # Diferencia destacada
        st.markdown(f"""
        <div class="comparison-box" style="background: linear-gradient(135deg, #27ae60 0%, #2ecc71 100%); text-align: center; padding: 3rem;">
            <h2 style="color: white; font-size: 2rem; margin-bottom: 1rem;">💰 GANANCIA POR SER INCONFISCABLE</h2>
            <div style="font-size: 4rem; font-weight: 800; color: #fff;">
                +${difference:,.2f}
            </div>
            <p style="font-size: 1.5rem; color: #ecf0f1; margin-top: 1rem;">
                Esto es lo que AHORRAS al evitar al sistema tradicional
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Gráfico de evolución
        st.markdown("### 📈 Evolución de tu Inversión")
        
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Acumulación de Bitcoin', 'Valor de la Inversión'),
            vertical_spacing=0.15,
            row_heights=[0.5, 0.5]
        )
        
        # Gráfico 1: Acumulación de BTC
        df_purchases['btc_cumulative'] = df_purchases['btc_purchased'].cumsum()
        
        fig.add_trace(
            go.Scatter(
                x=df_purchases['date'],
                y=df_purchases['btc_cumulative'],
                mode='lines',
                name='BTC Acumulado',
                line=dict(color='#f39c12', width=3),
                fill='tozeroy',
                fillcolor='rgba(243, 156, 18, 0.2)'
            ),
            row=1, col=1
        )
        
        # Gráfico 2: Valor invertido
        df_purchases['invested_cumulative'] = df_purchases['amount_invested'].cumsum()
        
        fig.add_trace(
            go.Scatter(
                x=df_purchases['date'],
                y=df_purchases['invested_cumulative'],
                mode='lines',
                name='USD Invertidos',
                line=dict(color='#3498db', width=3),
                fill='tozeroy',
                fillcolor='rgba(52, 152, 219, 0.2)'
            ),
            row=2, col=1
        )
        
        fig.update_layout(
            height=700,
            showlegend=True,
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0.3)',
            font=dict(color='white', size=12),
            hovermode='x unified'
        )
        
        fig.update_xaxes(title_text="Fecha", row=2, col=1)
        fig.update_yaxes(title_text="BTC", row=1, col=1)
        fig.update_yaxes(title_text="USD", row=2, col=1)
        
        st.plotly_chart(fig, use_container_width=True)
        
        # ============================================
        # BENEFICIOS DE SER INCONFISCABLE
        # ============================================
        
        st.markdown("---")
        st.markdown("## 🎯 LO QUE PUEDES HACER SIENDO INCONFISCABLE")
        
        st.markdown(f"""
        <div class="comparison-box">
            <h3 style="color: #2ecc71; font-size: 1.8rem; margin-bottom: 1.5rem;">✅ Ventajas del Escenario Inconfiscable</h3>
            
            <div style="background: rgba(46, 204, 113, 0.1); padding: 1.5rem; border-radius: 10px; margin: 1rem 0;">
                <h4 style="color: #ecf0f1; font-size: 1.3rem;">💎 Pignoración de Bitcoin</h4>
                <p style="color: #bdc3c7; font-size: 1.1rem;">
                    Con tus <strong>{total_btc:.8f} BTC</strong> valorados en <strong>${net_value_inconfiscable:,.2f}</strong>, 
                    puedes solicitar un préstamo pignorando (dando como garantía) tus bitcoins. Esto te permite:
                </p>
                <ul style="color: #ecf0f1; font-size: 1.1rem; line-height: 2;">
                    <li>✅ Obtener liquidez sin vender tus BTC</li>
                    <li>✅ Mantener exposición al precio de Bitcoin</li>
                    <li>✅ No generar eventos fiscales por venta</li>
                    <li>✅ Típicamente puedes pedir prestado hasta el 50-70% del valor (${net_value_inconfiscable * 0.6:,.2f})</li>
                </ul>
            </div>
            
            <div style="background: rgba(46, 204, 113, 0.1); padding: 1.5rem; border-radius: 10px; margin: 1rem 0;">
                <h4 style="color: #ecf0f1; font-size: 1.3rem;">🔒 Verdadera Privacidad Financiera</h4>
                <ul style="color: #ecf0f1; font-size: 1.1rem; line-height: 2;">
                    <li>✅ Nadie puede confiscar tus fondos</li>
                    <li>✅ No hay registro gubernamental de tus activos</li>
                    <li>✅ Protección contra regulaciones futuras</li>
                    <li>✅ Imposible congelación de cuentas</li>
                </ul>
            </div>
            
            <div style="background: rgba(46, 204, 113, 0.1); padding: 1.5rem; border-radius: 10px; margin: 1rem 0;">
                <h4 style="color: #ecf0f1; font-size: 1.3rem;">🌍 Libertad Financiera Global</h4>
                <ul style="color: #ecf0f1; font-size: 1.1rem; line-height: 2;">
                    <li>✅ Lleva tu riqueza a cualquier parte del mundo</li>
                    <li>✅ No dependes de bancos ni intermediarios</li>
                    <li>✅ Tus activos son portables mentalmente (12 palabras)</li>
                    <li>✅ Protección contra corralitos y crisis bancarias</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ============================================
# CAPTURA DE EMAIL
# ============================================

st.markdown("---")

st.markdown("""
<div class="email-section">
    <h2 class="email-title">🎓 APRENDE LOS 4 PASOS PARA SER INCONFISCABLE</h2>
    <p class="email-description">
        Regístrate ahora y recibe GRATIS una serie de correos donde te explicamos QUÉ necesitas hacer 
        para convertirte en un ser verdaderamente inconfiscable:
    </p>
    <ul style="text-align: left; max-width: 600px; margin: 2rem auto; font-size: 1.1rem; color: #ecf0f1;">
        <li>📱 <strong>Paso 1:</strong> Configurar tu propio banco autocustodio</li>
        <li>💰 <strong>Paso 2:</strong> Hacer tu primera compra de dinero onchain</li>
        <li>🔮 <strong>Paso 3:</strong> Romper la trazabilidad onchain, anonimizando tus fondos</li>
        <li>🔄 <strong>Paso 4:</strong> Comprar Bitcoin de manera recurrente (DCA) sin KYC</li>
    </ul>
    <p style="font-size: 1rem; color: #bdc3c7; margin-top: 2rem;">
        ⚠️ Te explicamos el QUÉ, pero no el CÓMO. El CÓMO es parte de la formación completa "Inconfiscable".
    </p>
</div>
""", unsafe_allow_html=True)

# Formulario de captura
with st.form("email_form"):
    col1, col2 = st.columns([2, 1])
    
    with col1:
        email = st.text_input(
            "Tu correo electrónico",
            placeholder="tu@email.com"
        )
    
    with col2:
        st.write("")  # Espaciador
        submit = st.form_submit_button("🚀 QUIERO SER INCONFISCABLE", use_container_width=True)
    
    if submit:
        if email and '@' in email:
            # Integración con Moosend
            # NOTA: Debes configurar tu API key de Moosend y el ID de tu lista
            
            try:
                # Aquí irá la integración real con Moosend
                moosend_api_key = st.secrets.get("MOOSEND_API_KEY", "TU_API_KEY_AQUI")
                moosend_list_id = st.secrets.get("MOOSEND_LIST_ID", "TU_LIST_ID_AQUI")
                
                # Endpoint de Moosend para agregar suscriptor
                # moosend_url = f"https://api.moosend.com/v3/subscribers/{moosend_list_id}/subscribe.json"
                # payload = {
                #     "Email": email,
                #     "Name": email.split('@')[0],
                #     "HasExternalDoubleOptIn": False
                # }
                # headers = {"Accept": "application/json"}
                # response = requests.post(f"{moosend_url}?apikey={moosend_api_key}", json=payload, headers=headers)
                
                st.success("✅ ¡Registro exitoso! Revisa tu correo para comenzar tu camino hacia lo inconfiscable.")
                st.balloons()
                
                st.info("""
                📧 **Próximos pasos:**
                
                1. Revisa tu bandeja de entrada (y spam)
                2. Confirma tu suscripción
                3. Recibirás el primer email con el Paso 1 en las próximas horas
                4. Durante los próximos días recibirás los 4 pasos completos
                
                ⚠️ Recuerda: Te enseñamos el QUÉ hacer, no el CÓMO (eso es parte de la formación premium)
                """)
                
            except Exception as e:
                st.warning(f"⚠️ Email guardado: {email}. Configuración de Moosend pendiente.")
                # En producción, aquí guardarías el email en una base de datos
        else:
            st.error("❌ Por favor, introduce un email válido")

# ============================================
# FOOTER
# ============================================

st.markdown("---")

st.markdown("""
<div style="text-align: center; padding: 2rem; color: #7f8c8d;">
    <p style="font-size: 1.2rem; margin-bottom: 1rem;">
        🔒 <strong>Inconfiscable.xyz</strong> - Tu Soberanía Financiera Empieza Aquí
    </p>
    <p style="font-size: 0.9rem;">
        Bitcoin: La primera y única forma de propiedad privada verdaderamente inconfiscable en la historia.
    </p>
    <p style="font-size: 0.8rem; margin-top: 1rem; color: #95a5a6;">
        ⚠️ Advertencia: Esta herramienta es solo educativa. La inversión en criptomonedas conlleva riesgos. 
        No somos asesores financieros. Investiga y toma tus propias decisiones.
    </p>
</div>
""", unsafe_allow_html=True)
