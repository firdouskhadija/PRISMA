import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import time
import sys
import os
import io # Added for potential future use or debugging

# Add project root to path to allow imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from src.data_stream.finnhub_api import FinnhubClient
from src.preprocessing.text_cleaning import clean_text
from src.model.finbert_model import FinBERTModel
from src.model.inference import predict_sentiment
from src.trading.signal_generation import generate_signal

def main():
    # Page Config
    st.set_page_config(page_title="PRISMA Trading Engine", layout="wide")

    # Custom Glassmorphism CSS
    st.markdown("""
<style>
    /* Background */
    .stApp {
        background: linear-gradient(135deg, #120136 0%, #030b3e 100%);
        color: white;
        font-family: 'Inter', sans-serif;
    }
    
    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    /* Headers */
    h1, h2, h3, h4, h5, h6 {
        color: white !important;
        font-weight: 600;
    }
    
    /* Metrics */
    div[data-testid="stMetricValue"] {
        color: #00f2ff; /* Neon Cyan */
        text-shadow: 0 0 10px rgba(0, 242, 255, 0.5);
    }
    
    /* DataFrame */
    div[data-testid="stDataFrame"] {
        background: transparent;
    }
</style>
""", unsafe_allow_html=True)

    # Title
    st.markdown("<h1 style='text-align: center; margin-bottom: 30px;'>PRISMA <span style='font-size: 0.5em; opacity: 0.7;'>Real-Time Financial Sentiment Engine</span></h1>", unsafe_allow_html=True)

    # Sidebar
    with st.sidebar:
        st.markdown("### Configuration")
        symbol = st.text_input("Stock Symbol", value="AAPL")
        api_key = st.text_input("Finnhub API Key", type="password")
        
        if st.button("Start Engine"):
            if not api_key:
                 st.warning("Please provide a Finnhub API Key or ensure it's in environment variables.")
            st.session_state['running'] = True
        
        if st.button("Stop"):
            st.session_state['running'] = False

    # State Initialization
    if 'running' not in st.session_state:
        st.session_state['running'] = False
    if 'history' not in st.session_state:
        st.session_state['history'] = pd.DataFrame(columns=['Time', 'Price', 'Signal', 'Sentiment'])

    # Main Layout
    col1, col2 = st.columns([2, 1])

    # Backend Initialization (Cached)
    @st.cache_resource
    def load_models():
        return FinBERTModel()

    finbert = load_models()
    client = FinnhubClient(api_key=api_key if api_key else None)

    placeholder = st.empty()

    if st.session_state['running']:
        while True:
            with placeholder.container():
                # 1. Fetch Data
                # Mocking price for stable demonstration if API fails or market closed
                quote = client.get_quote(symbol)
                current_price = quote['c'] if quote else 150.00
                
                # Fetch News (taking latest one)
                news_items = client.get_company_news(symbol, start_date=pd.Timestamp.now().strftime('%Y-%m-%d'), end_date=pd.Timestamp.now().strftime('%Y-%m-%d'))
                
                # If no company news, try general news for demo
                if not news_items:
                    news_items = client.get_news()
                    
                latest_news = news_items[0] if news_items else {"headline": "No recent news found.", "summary": "Market is quiet."}
                news_text = latest_news.get('headline', '') + ". " + latest_news.get('summary', '')
                
                # 2. Preprocess & Analyze
                clean_news = clean_text(news_text)
                sentiment_probs = predict_sentiment(clean_news, finbert)
                signal = generate_signal(sentiment_probs)
                
                # 3. Update History
                new_row = {
                    'Time': pd.Timestamp.now().strftime('%H:%M:%S'),
                    'Price': current_price,
                    'Signal': signal,
                    'Sentiment': max(sentiment_probs, key=sentiment_probs.get) if sentiment_probs else 'Neutral'
                }
                # Using concat instead of append (deprecated)
                st.session_state['history'] = pd.concat([pd.DataFrame([new_row]), st.session_state['history']]).head(20)

                # 4. Dashboard Grid
                
                # Row A: Metrics & Signal
                m1, m2, m3 = st.columns(3)
                with m1:
                    st.markdown(f"""
                    <div class="glass-card">
                        <h4>Price ({symbol})</h4>
                        <h2 style="color: #00f2ff;">${current_price}</h2>
                    </div>
                    """, unsafe_allow_html=True)
                
                with m2:
                    color = "#00ff00" if signal == 'BUY' else "#ff0000" if signal == 'SELL' else "#ffffff"
                    st.markdown(f"""
                    <div class="glass-card">
                        <h4>Trading Signal</h4>
                        <h2 style="color: {color}; text-shadow: 0 0 10px {color};">{signal}</h2>
                    </div>
                    """, unsafe_allow_html=True)
                    
                with m3:
                    sent_score = sentiment_probs['positive'] if sentiment_probs else 0
                    st.markdown(f"""
                    <div class="glass-card">
                        <h4>Positivity Score</h4>
                        <h2 style="color: #d000ff;">{sent_score:.2f}</h2>
                    </div>
                    """, unsafe_allow_html=True)

                # Row B: Chart & News
                c1, c2 = st.columns([2, 1])
                
                with c1:
                    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                    st.subheader("Price History ( simulated )")
                    # Simple Plotly Chart
                    fig = go.Figure()
                    # Create a sequence for x-axis based on history length needed to reverse the dataframe for plotting
                    plot_data = st.session_state['history'].iloc[::-1]
                    fig.add_trace(go.Scatter(x=plot_data['Time'], y=plot_data['Price'], mode='lines', line=dict(color='#00f2ff', width=3)))
                    fig.update_layout(
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font=dict(color='white'),
                        margin=dict(l=0, r=0, t=0, b=0),
                        height=300
                    )
                    st.plotly_chart(fig, use_container_width=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                with c2:
                    st.markdown(f"""
                    <div class="glass-card">
                        <h4>Latest News</h4>
                        <p style="font-size:0.9em; opacity: 0.8;">{latest_news.get('headline', 'N/A')}</p>
                        <hr style="border-color: rgba(255,255,255,0.1);">
                        <p style="font-size:0.8em; color: #aaa;">{latest_news.get('source', 'Unknown source')}</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Row C: Data Table
                st.markdown("### Signal Log")
                st.dataframe(st.session_state['history'], use_container_width=True)

                time.sleep(2) # Polling interval
    else:
        st.info("Click 'Start Engine' in the sidebar to begin streaming.")

if __name__ == "__main__":
    main()
