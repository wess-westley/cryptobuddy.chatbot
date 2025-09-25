# Enhanced Cryptocurrency Advisor with Graphs and Charts
import ipywidgets as widgets
from IPython.display import display, HTML, clear_output
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib.patches import Shadow
import plotly.graph_objects as go
import plotly.express as px

# Set up plotting style
plt.style.use('default')
sns.set_palette("husl")

# Clear previous outputs
clear_output(wait=True)

# Enhanced Custom CSS with chart styling
style = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600&display=swap');

* {
    font-family: 'Poppins', sans-serif;
}

.chat-container {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 20px;
    padding: 20px;
    margin: 10px 0;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

.user-message {
    background: #ffffff;
    color: #333;
    padding: 12px 18px;
    border-radius: 18px 18px 0 18px;
    margin: 8px 0;
    max-width: 70%;
    margin-left: auto;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    border: 1px solid #e0e0e0;
}

.bot-message {
    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    color: white;
    padding: 12px 18px;
    border-radius: 18px 18px 18px 0;
    margin: 8px 0;
    max-width: 70%;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}

.system-message {
    background: #ffeaa7;
    color: #2d3436;
    padding: 10px 15px;
    border-radius: 10px;
    margin: 8px 0;
    text-align: center;
    font-style: italic;
}

.crypto-card {
    background: white;
    border-radius: 15px;
    padding: 15px;
    margin: 10px 0;
    box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    border-left: 4px solid #667eea;
}

.chart-container {
    background: white;
    border-radius: 15px;
    padding: 20px;
    margin: 15px 0;
    box-shadow: 0 5px 20px rgba(0,0,0,0.1);
    border: 1px solid #e0e0e0;
}

.advice-good {
    border-left: 4px solid #00b894;
}

.advice-caution {
    border-left: 4px solid #fdcb6e;
}

.advice-risk {
    border-left: 4px solid #e17055;
}

.grid-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 15px;
    margin: 15px 0;
}
</style>
"""

display(HTML(style))

# Enhanced cryptocurrency dataset with more data for charts
crypto_data = {
    'Bitcoin (BTC)': {
        'current_price': 43250,
        '24h_change': 2.3,
        '7d_change': 5.7,
        '30d_change': 15.2,
        'sustainability_score': 45,
        'energy_consumption': 'High',
        'market_cap': 845000000000,
        'volume_24h': 28500000000,
        'market_cap_rank': 1,
        'description': 'The original cryptocurrency, known for security but high energy usage',
        'risk_level': 'Medium',
        'category': 'Store of Value',
        'launch_year': 2009
    },
    'Ethereum (ETH)': {
        'current_price': 2580,
        '24h_change': 1.8,
        '7d_change': 3.2,
        '30d_change': 22.5,
        'sustainability_score': 65,
        'energy_consumption': 'Medium',
        'market_cap': 310000000000,
        'volume_24h': 15200000000,
        'market_cap_rank': 2,
        'description': 'Smart contract platform, transitioning to more efficient Proof-of-Stake',
        'risk_level': 'Medium',
        'category': 'Smart Contract',
        'launch_year': 2015
    },
    'Cardano (ADA)': {
        'current_price': 0.52,
        '24h_change': -0.5,
        '7d_change': 1.8,
        '30d_change': 8.3,
        'sustainability_score': 85,
        'energy_consumption': 'Low',
        'market_cap': 18500000000,
        'volume_24h': 450000000,
        'market_cap_rank': 8,
        'description': 'Research-driven blockchain with focus on sustainability',
        'risk_level': 'Low',
        'category': 'Smart Contract',
        'launch_year': 2017
    },
    'Solana (SOL)': {
        'current_price': 102,
        '24h_change': 5.2,
        '7d_change': 12.7,
        '30d_change': 45.8,
        'sustainability_score': 70,
        'energy_consumption': 'Low',
        'market_cap': 44000000000,
        'volume_24h': 3800000000,
        'market_cap_rank': 5,
        'description': 'High-speed blockchain with growing ecosystem',
        'risk_level': 'High',
        'category': 'Smart Contract',
        'launch_year': 2020
    },
    'Algorand (ALGO)': {
        'current_price': 0.18,
        '24h_change': 1.2,
        '7d_change': 2.5,
        '30d_change': 5.7,
        'sustainability_score': 95,
        'energy_consumption': 'Very Low',
        'market_cap': 1500000000,
        'volume_24h': 85000000,
        'market_cap_rank': 35,
        'description': 'Carbon-negative blockchain with instant transactions',
        'risk_level': 'Low',
        'category': 'Smart Contract',
        'launch_year': 2019
    }
}

class CryptoAdvisor:
    def __init__(self):
        self.conversation_history = []
        self.user_preferences = {}
        
    def analyze_profitability(self, crypto_name):
        """Analyze cryptocurrency profitability based on price trends"""
        crypto = crypto_data[crypto_name]
        change = crypto['24h_change']
        
        if change > 5:
            return "🚀 Strong bullish trend - High short-term profit potential"
        elif change > 1:
            return "📈 Moderate growth - Good profit potential"
        elif change > -1:
            return "📊 Stable - Moderate profit potential"
        else:
            return "⚠️ Bearish trend - Consider waiting for better entry"
    
    def analyze_sustainability(self, crypto_name):
        """Analyze cryptocurrency sustainability"""
        crypto = crypto_data[crypto_name]
        score = crypto['sustainability_score']
        
        if score >= 80:
            return "🌱 Excellent sustainability - Environmentally friendly choice"
        elif score >= 60:
            return "✅ Good sustainability - Balanced approach"
        elif score >= 40:
            return "⚖️ Moderate sustainability - Room for improvement"
        else:
            return "🔴 Low sustainability - High environmental impact"
    
    def create_price_trend_chart(self, crypto_name):
        """Create a price trend chart for a cryptocurrency"""
        crypto = crypto_data[crypto_name]
        
        # Simulate price data for the last 30 days
        days = list(range(30, 0, -1))
        base_price = crypto['current_price'] / (1 + crypto['30d_change']/100)
        prices = [base_price * (1 + (crypto['30d_change']/100) * (i/29)) for i in range(30)]
        
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(days, prices, linewidth=2.5, color='#667eea', marker='o', markersize=4)
        ax.fill_between(days, prices, alpha=0.3, color='#667eea')
        ax.set_title(f'{crypto_name} - 30-Day Price Trend', fontsize=14, fontweight='bold')
        ax.set_xlabel('Days Ago')
        ax.set_ylabel('Price (USD)')
        ax.grid(True, alpha=0.3)
        ax.set_xticks([30, 20, 10, 1])
        
        # Add current price annotation
        current_price = prices[-1]
        ax.annotate(f'Current: ${current_price:,.2f}', 
                   xy=(1, current_price), xytext=(10, current_price * 1.1),
                   arrowprops=dict(arrowstyle='->', color='#e17055'),
                   fontweight='bold')
        
        plt.tight_layout()
        return fig
    
    def create_sustainability_pie_chart(self, crypto_name):
        """Create a sustainability breakdown pie chart"""
        crypto = crypto_data[crypto_name]
        score = crypto['sustainability_score']
        
        labels = ['Sustainability Score', 'Improvement Needed']
        sizes = [score, 100 - score]
        colors = ['#00b894', '#ffeaa7']
        
        fig, ax = plt.subplots(figsize=(8, 6))
        wedges, texts, autotexts = ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%',
                                         startangle=90, shadow=True)
        
        # Enhance the pie chart
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        ax.set_title(f'{crypto_name} Sustainability Score', fontsize=14, fontweight='bold')
        plt.tight_layout()
        return fig
    
    def create_performance_comparison_chart(self, selected_cryptos=None):
        """Create a comparison chart for multiple cryptocurrencies"""
        if selected_cryptos is None:
            selected_cryptos = list(crypto_data.keys())[:4]
        
        cryptos = [c for c in selected_cryptos if c in crypto_data]
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
        
        # Price comparison
        prices = [crypto_data[c]['current_price'] for c in cryptos]
        bars1 = ax1.bar(cryptos, prices, color=['#667eea', '#764ba2', '#f093fb', '#f5576c'][:len(cryptos)])
        ax1.set_title('Current Price Comparison', fontweight='bold')
        ax1.set_ylabel('Price (USD)')
        ax1.tick_params(axis='x', rotation=45)
        
        # Add value labels on bars
        for bar, price in zip(bars1, prices):
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height + max(prices)*0.01,
                    f'${price:,.2f}', ha='center', va='bottom', fontweight='bold')
        
        # 24h Change comparison
        changes = [crypto_data[c]['24h_change'] for c in cryptos]
        colors = ['#00b894' if x > 0 else '#e17055' for x in changes]
        bars2 = ax2.bar(cryptos, changes, color=colors)
        ax2.set_title('24h Price Change (%)', fontweight='bold')
        ax2.set_ylabel('Percentage Change')
        ax2.tick_params(axis='x', rotation=45)
        ax2.axhline(y=0, color='black', linestyle='-', alpha=0.3)
        
        # Sustainability comparison
        sustainability = [crypto_data[c]['sustainability_score'] for c in cryptos]
        bars3 = ax3.bar(cryptos, sustainability, color='#74b9ff')
        ax3.set_title('Sustainability Scores', fontweight='bold')
        ax3.set_ylabel('Score (0-100)')
        ax3.set_ylim(0, 100)
        ax3.tick_params(axis='x', rotation=45)
        
        # Market Cap comparison (log scale)
        market_caps = [crypto_data[c]['market_cap'] for c in cryptos]
        bars4 = ax4.bar(cryptos, market_caps, color='#a29bfe')
        ax4.set_title('Market Capitalization', fontweight='bold')
        ax4.set_ylabel('Market Cap (USD)')
        ax4.tick_params(axis='x', rotation=45)
        ax4.set_yscale('log')
        
        plt.tight_layout()
        return fig
    
    def create_risk_reward_scatter(self):
        """Create a risk-reward scatter plot"""
        cryptos = list(crypto_data.keys())
        
        fig, ax = plt.subplots(figsize=(12, 8))
        
        for crypto in cryptos:
            data = crypto_data[crypto]
            reward = data['30d_change']  # Using 30d change as reward proxy
            risk = 100 - data['sustainability_score']  # Inverse of sustainability as risk proxy
            size = np.log(data['market_cap']) / 10  # Size based on market cap
            
            ax.scatter(risk, reward, s=size*500, alpha=0.7, label=crypto)
            ax.annotate(crypto.split(' ')[0], (risk, reward), 
                       xytext=(5, 5), textcoords='offset points', fontweight='bold')
        
        ax.axhline(y=0, color='red', linestyle='--', alpha=0.5)
        ax.axvline(x=50, color='blue', linestyle='--', alpha=0.5)
        ax.set_xlabel('Risk (Lower Sustainability = Higher Risk)')
        ax.set_ylabel('Reward (30-Day Price Change %)')
        ax.set_title('Risk-Reward Analysis of Cryptocurrencies', fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        # Add quadrant labels
        ax.text(25, 25, 'High Risk\nHigh Reward', ha='center', va='center', 
                fontsize=12, fontweight='bold', color='red')
        ax.text(25, -10, 'High Risk\nLow Reward', ha='center', va='center', 
                fontsize=12, fontweight='bold', color='orange')
        ax.text(75, 25, 'Low Risk\nHigh Reward', ha='center', va='center', 
                fontsize=12, fontweight='bold', color='green')
        ax.text(75, -10, 'Low Risk\nLow Reward', ha='center', va='center', 
                fontsize=12, fontweight='bold', color='blue')
        
        plt.tight_layout()
        return fig
    
    def create_market_distribution_pie(self):
        """Create a market distribution pie chart"""
        cryptos = list(crypto_data.keys())
        market_caps = [crypto_data[c]['market_cap'] for c in cryptos]
        total_mcap = sum(market_caps)
        
        # Colors for each cryptocurrency
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FECA57']
        
        fig, ax = plt.subplots(figsize=(10, 8))
        wedges, texts, autotexts = ax.pie(market_caps, labels=cryptos, colors=colors, 
                                         autopct=lambda p: f'{p:.1f}%\\n(${p*total_mcap/100:,.0f}B)',
                                         startangle=90, shadow=True)
        
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        ax.set_title('Cryptocurrency Market Distribution', fontsize=16, fontweight='bold')
        plt.tight_layout()
        return fig
    
    def generate_advice(self, crypto_name, investment_amount=1000, timeframe='medium'):
        """Generate comprehensive investment advice"""
        crypto = crypto_data[crypto_name]
        
        profitability = self.analyze_profitability(crypto_name)
        sustainability = self.analyze_sustainability(crypto_name)
        
        # Risk assessment
        risk_factors = []
        if crypto['risk_level'] == 'High':
            risk_factors.append("High volatility")
        if crypto['sustainability_score'] < 50:
            risk_factors.append("Environmental concerns")
        if crypto['market_cap_rank'] > 10:
            risk_factors.append("Lower market cap - higher risk")
        
        # Recommendation logic
        score = (crypto['24h_change'] * 2) + (crypto['sustainability_score'] / 10)
        
        if score > 15:
            recommendation = "STRONG BUY 💎"
            confidence = "High"
        elif score > 10:
            recommendation = "BUY 👍"
            confidence = "Medium"
        elif score > 5:
            recommendation = "HOLD ⏳"
            confidence = "Medium"
        else:
            recommendation = "RESEARCH MORE 🔍"
            confidence = "Low"
        
        advice_class = 'good' if score > 10 else 'caution' if score > 5 else 'risk'
        
        advice = f"""
        <div class='crypto-card advice-{advice_class}'>
            <h3>💰 {crypto_name} Analysis</h3>
            <p><strong>Current Price:</strong> ${crypto['current_price']:,.2f}</p>
            <p><strong>24h Change:</strong> {crypto['24h_change']}%</p>
            <p><strong>7d Change:</strong> {crypto['7d_change']}%</p>
            <p><strong>30d Change:</strong> {crypto['30d_change']}%</p>
            <p><strong>Profitability:</strong> {profitability}</p>
            <p><strong>Sustainability:</strong> {sustainability}</p>
            <p><strong>Risk Factors:</strong> {', '.join(risk_factors) if risk_factors else 'Low risk profile'}</p>
            <p><strong>Market Cap Rank:</strong> #{crypto['market_cap_rank']}</p>
            <p><strong>Recommendation:</strong> {recommendation}</p>
            <p><strong>Confidence:</strong> {confidence}</p>
            <p><strong>Description:</strong> {crypto['description']}</p>
        </div>
        """
        
        return advice
    
    def compare_cryptos(self, crypto_list):
        """Compare multiple cryptocurrencies"""
        comparison_data = []
        for crypto in crypto_list:
            if crypto in crypto_data:
                data = crypto_data[crypto]
                score = (data['24h_change'] * 2) + (data['sustainability_score'] / 10)
                comparison_data.append({
                    'name': crypto,
                    'price': data['current_price'],
                    'change': data['24h_change'],
                    'sustainability': data['sustainability_score'],
                    'score': score
                })
        
        # Create comparison chart
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
        
        names = [item['name'] for item in comparison_data]
        changes = [item['change'] for item in comparison_data]
        sustainability = [item['sustainability'] for item in comparison_data]
        
        # Price change chart
        bars = ax1.bar(names, changes, color=['#00b894' if x > 0 else '#e17055' for x in changes])
        ax1.set_title('24h Price Change (%)', fontweight='bold')
        ax1.set_ylabel('Percentage Change')
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45)
        
        # Add value labels on bars
        for bar, change in zip(bars, changes):
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'{change:.1f}%', ha='center', va='bottom' if change > 0 else 'top')
        
        # Sustainability chart
        ax2.bar(names, sustainability, color='#74b9ff')
        ax2.set_title('Sustainability Score', fontweight='bold')
        ax2.set_ylabel('Score (0-100)')
        ax2.set_ylim(0, 100)
        plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45)
        
        plt.tight_layout()
        plt.show()
        
        return comparison_data

def investment_simulator():
    """Simple investment simulator"""
    display(HTML("<div class='system-message'>💼 Investment Simulator</div>"))
    
    crypto_select = widgets.Dropdown(
        options=list(crypto_data.keys()),
        description='Cryptocurrency:',
        layout=widgets.Layout(width='300px')
    )
    
    amount_slider = widgets.IntSlider(
        value=1000,
        min=100,
        max=10000,
        step=100,
        description='Investment: $',
        layout=widgets.Layout(width='400px')
    )
    
    months_slider = widgets.IntSlider(
        value=12,
        min=1,
        max=60,
        description='Months:',
        layout=widgets.Layout(width='400px')
    )
    
    simulate_btn = widgets.Button(description='Simulate Investment', button_style='success')
    
    def on_simulate(b):
        crypto = crypto_select.value
        data = crypto_data[crypto]
        
        # Simple simulation based on historical volatility
        monthly_return = data['24h_change'] / 30  # Simplified model
        final_amount = amount_slider.value * (1 + monthly_return/100) ** months_slider.value
        
        # Create simulation chart
        months = list(range(months_slider.value + 1))
        amounts = [amount_slider.value * (1 + monthly_return/100) ** m for m in months]
        
        plt.figure(figsize=(10, 4))
        plt.plot(months, amounts, linewidth=2, color='#00b894')
        plt.fill_between(months, amounts, alpha=0.3, color='#00b894')
        plt.title(f'Investment Simulation: {crypto}', fontweight='bold')
        plt.xlabel('Months')
        plt.ylabel('Investment Value ($)')
        plt.grid(True, alpha=0.3)
        plt.show()
        
        display(HTML(f"""
        <div class='crypto-card'>
            <h4>Simulation Results for {crypto}</h4>
            <p>Initial Investment: ${amount_slider.value:,.2f}</p>
            <p>Projected Value after {months_slider.value} months: ${final_amount:,.2f}</p>
            <p>Potential Return: ${final_amount - amount_slider.value:,.2f}</p>
            <p><em>Note: This is a simplified simulation. Actual results may vary.</em></p>
        </div>
        """))
    
    simulate_btn.on_click(on_simulate)
    
    display(widgets.VBox([crypto_select, amount_slider, months_slider, simulate_btn]))

# UI Functions
def display_message(message, message_type='user'):
    """Display message in chat interface"""
    with chat_output:
        if message_type == 'user':
            display(HTML(f"<div class='user-message'><strong>You:</strong> {message}</div>"))
        elif message_type == 'bot':
            display(HTML(f"<div class='bot-message'><strong>Financial Sidekick:</strong> {message}</div>"))
        elif message_type == 'system':
            display(HTML(f"<div class='system-message'>{message}</div>"))

def extract_crypto_name(message):
    """Extract cryptocurrency name from message"""
    message_lower = message.lower()
    if 'bitcoin' in message_lower or 'btc' in message_lower:
        return 'Bitcoin (BTC)'
    elif 'ethereum' in message_lower or 'eth' in message_lower:
        return 'Ethereum (ETH)'
    elif 'cardano' in message_lower or 'ada' in message_lower:
        return 'Cardano (ADA)'
    elif 'solana' in message_lower or 'sol' in message_lower:
        return 'Solana (SOL)'
    elif 'algorand' in message_lower or 'algo' in message_lower:
        return 'Algorand (ALGO)'
    return None

def generate_bot_response(message):
    """Generate bot response based on user input"""
    message_lower = message.lower()
    
    if any(word in message_lower for word in ['hello', 'hi', 'hey', 'hola']):
        return "Hello! I'm your AI Financial Sidekick! 🤖 I can show you charts and graphs for better crypto analysis!"
    
    elif any(word in message_lower for word in ['chart', 'graph', 'visual', 'plot']):
        return "I can create various charts! Try: 'Price chart for Bitcoin', 'Comparison charts', 'Pie charts', or 'Risk analysis'"
    
    elif 'price chart' in message_lower or 'trend' in message_lower:
        crypto = extract_crypto_name(message_lower)
        if crypto:
            return f"Showing price trend chart for {crypto}..."
        return "Which cryptocurrency would you like to see a price chart for? (BTC, ETH, ADA, SOL, ALGO)"
    
    elif 'pie chart' in message_lower or 'distribution' in message_lower:
        if 'market' in message_lower:
            return "Showing market distribution pie chart..."
        return "I can show sustainability pie charts or market distribution charts. Which one would you like?"
    
    elif 'comparison' in message_lower or 'compare' in message_lower:
        return "I'll create a comprehensive comparison chart for you..."
    
    elif 'risk' in message_lower or 'scatter' in message_lower:
        return "Showing risk-reward analysis scatter plot..."
    
    elif any(word in message_lower for word in ['advice', 'recommend', 'suggest']):
        return "I'd be happy to provide cryptocurrency advice with visual charts! Which coin are you interested in?"
    
    elif any(crypto in message_lower for crypto in ['bitcoin', 'ethereum', 'cardano', 'solana', 'algorand', 'btc', 'eth', 'ada', 'sol', 'algo']):
        crypto = extract_crypto_name(message_lower)
        if crypto:
            return f"Analyzing {crypto} with visual charts..."
        return advisor.generate_advice(extract_crypto_name(message_lower))
    
    elif 'simulator' in message_lower or 'simulate' in message_lower:
        return "Opening investment simulator..."
    
    else:
        return "I can create beautiful charts and graphs for cryptocurrency analysis! Try asking for: price charts, pie charts, comparisons, or risk analysis."

# Event Handlers
def on_send_button_clicked(b):
    """Handle send button click"""
    message = message_input.value.strip()
    if message:
        display_message(message, 'user')
        
        # Handle chart requests
        if 'price chart' in message.lower() or 'trend' in message.lower():
            crypto = extract_crypto_name(message.lower())
            if crypto:
                with chat_output:
                    display(HTML(f"<div class='system-message'>📈 Price Trend Chart for {crypto}</div>"))
                    display(HTML("<div class='chart-container'>"))
                    fig = advisor.create_price_trend_chart(crypto)
                    plt.show()
                    display(HTML("</div>"))
            else:
                display_message("Please specify which cryptocurrency you want a price chart for.", 'bot')
                
        elif 'pie chart' in message.lower():
            if 'market' in message.lower():
                with chat_output:
                    display(HTML("<div class='system-message'>🥧 Market Distribution Pie Chart</div>"))
                    display(HTML("<div class='chart-container'>"))
                    fig = advisor.create_market_distribution_pie()
                    plt.show()
                    display(HTML("</div>"))
            else:
                crypto = extract_crypto_name(message.lower())
                if crypto:
                    with chat_output:
                        display(HTML(f"<div class='system-message'>🌱 Sustainability Pie Chart for {crypto}</div>"))
                        display(HTML("<div class='chart-container'>"))
                        fig = advisor.create_sustainability_pie_chart(crypto)
                        plt.show()
                        display(HTML("</div>"))
                        
        elif 'comparison' in message.lower() or 'compare' in message.lower():
            with chat_output:
                display(HTML("<div class='system-message'>📊 Cryptocurrency Comparison Charts</div>"))
                display(HTML("<div class='chart-container'>"))
                fig = advisor.create_performance_comparison_chart()
                plt.show()
                display(HTML("</div>"))
                
        elif 'risk' in message.lower():
            with chat_output:
                display(HTML("<div class='system-message'>🎯 Risk-Reward Analysis</div>"))
                display(HTML("<div class='chart-container'>"))
                fig = advisor.create_risk_reward_scatter()
                plt.show()
                display(HTML("</div>"))
                
        elif 'simulator' in message.lower():
            with chat_output:
                investment_simulator()
                
        else:
            response = generate_bot_response(message)
            if response.startswith('<div'):
                with chat_output:
                    display(HTML(response))
            else:
                display_message(response, 'bot')
        
        message_input.value = ''
        chat_output.scroll_to_bottom()

def on_quick_action_clicked(btn):
    """Handle quick action button clicks"""
    action = btn.description
    
    if action == '📈 Price Charts':
        display_message("Select a cryptocurrency for price trend analysis:", 'system')
        show_crypto_buttons('price')
    elif action == '🥧 Pie Charts':
        display_message("Choose chart type:", 'system')
        show_pie_chart_options()
    elif action == '📊 Comparisons':
        with chat_output:
            display(HTML("<div class='system-message'>📊 Comprehensive Cryptocurrency Comparison</div>"))
            display(HTML("<div class='chart-container'>"))
            fig = advisor.create_performance_comparison_chart()
            plt.show()
            display(HTML("</div>"))
    elif action == '🎯 Risk Analysis':
        with chat_output:
            display(HTML("<div class='system-message'>🎯 Risk-Reward Analysis Scatter Plot</div>"))
            display(HTML("<div class='chart-container'>"))
            fig = advisor.create_risk_reward_scatter()
            plt.show()
            display(HTML("</div>"))
    elif action == '🌱 Sustainability':
        display_message("Select a cryptocurrency for sustainability analysis:", 'system')
        show_crypto_buttons('sustainability')
    elif action == '💼 Simulator':
        with chat_output:
            investment_simulator()

def show_crypto_buttons(chart_type):
    """Show cryptocurrency selection buttons"""
    with chat_output:
        buttons_container = widgets.HBox([])
        crypto_buttons = []
        
        for crypto in crypto_data.keys():
            btn = widgets.Button(
                description=crypto.split(' ')[0],
                button_style='info',
                layout=widgets.Layout(width='120px', margin='2px')
            )
            btn.on_click(lambda x, c=crypto, t=chart_type: on_crypto_selected(c, t))
            crypto_buttons.append(btn)
        
        buttons_container.children = crypto_buttons
        display(buttons_container)

def show_pie_chart_options():
    """Show pie chart options"""
    with chat_output:
        buttons_container = widgets.HBox([
            widgets.Button(description='Market Distribution', button_style='warning', layout=widgets.Layout(width='200px', margin='2px')),
            widgets.Button(description='Sustainability Scores', button_style='warning', layout=widgets.Layout(width='200px', margin='2px'))
        ])
        
        buttons_container.children[0].on_click(lambda x: show_market_pie())
        buttons_container.children[1].on_click(lambda x: show_sustainability_options())
        
        display(buttons_container)

def show_market_pie():
    """Show market distribution pie chart"""
    with chat_output:
        display(HTML("<div class='system-message'>🥧 Market Distribution Pie Chart</div>"))
        display(HTML("<div class='chart-container'>"))
        fig = advisor.create_market_distribution_pie()
        plt.show()
        display(HTML("</div>"))

def show_sustainability_options():
    """Show sustainability chart options"""
    display_message("Select a cryptocurrency for sustainability pie chart:", 'system')
    show_crypto_buttons('sustainability')

def on_crypto_selected(crypto_name, chart_type):
    """Handle cryptocurrency selection for specific chart type"""
    if chart_type == 'price':
        with chat_output:
            display(HTML(f"<div class='system-message'>📈 Price Trend Chart for {crypto_name}</div>"))
            display(HTML("<div class='chart-container'>"))
            fig = advisor.create_price_trend_chart(crypto_name)
            plt.show()
            display(HTML("</div>"))
    elif chart_type == 'sustainability':
        with chat_output:
            display(HTML(f"<div class='system-message'>🌱 Sustainability Analysis for {crypto_name}</div>"))
            display(HTML("<div class='chart-container'>"))
            fig = advisor.create_sustainability_pie_chart(crypto_name)
            plt.show()
            display(HTML("</div>"))
            # Also show the advice
            display(HTML(advisor.generate_advice(crypto_name)))

# Create the advisor instance
advisor = CryptoAdvisor()

# Create widgets
chat_output = widgets.Output(layout=widgets.Layout(
    height='500px',  # Increased height for charts
    width='100%',
    overflow_y='auto',
    border='1px solid #e0e0e0',
    padding='10px'
))

message_input = widgets.Text(
    placeholder='Type your message here... (e.g., "Show price chart for Bitcoin", "Comparison charts", "Pie charts")',
    layout=widgets.Layout(width='75%', margin='5px')
)

send_button = widgets.Button(
    description='Send',
    button_style='success',
    icon='rocket',
    layout=widgets.Layout(width='20%', margin='5px')
)

# Enhanced quick action buttons with chart options
quick_actions = widgets.HBox([
    widgets.Button(description='📈 Price Charts', button_style='info', layout=widgets.Layout(width='16%', margin='2px')),
    widgets.Button(description='🥧 Pie Charts', button_style='info', layout=widgets.Layout(width='16%', margin='2px')),
    widgets.Button(description='📊 Comparisons', button_style='info', layout=widgets.Layout(width='16%', margin='2px')),
    widgets.Button(description='🎯 Risk Analysis', button_style='info', layout=widgets.Layout(width='16%', margin='2px')),
    widgets.Button(description='🌱 Sustainability', button_style='info', layout=widgets.Layout(width='16%', margin='2px')),
    widgets.Button(description='💼 Simulator', button_style='warning', layout=widgets.Layout(width='16%', margin='2px'))
])

# Connect event handlers
send_button.on_click(on_send_button_clicked)
for button in quick_actions.children:
    button.on_click(on_quick_action_clicked)

# JavaScript for Enter key support
enter_key_js = """
<script>
document.addEventListener('DOMContentLoaded', function() {
    const textInput = document.querySelector('input[type="text"]');
    if (textInput) {
        textInput.addEventListener('keydown', function(event) {
            if (event.key === 'Enter') {
                event.preventDefault();
                const sendButton = document.querySelector('.jp-Button[icon="rocket"]');
                if (sendButton) {
                    sendButton.click();
                }
            }
        });
    }
});
</script>
"""
display(HTML(enter_key_js))

# Initial welcome message with chart examples
with chat_output:
    display(HTML("""
    <div class='chat-container'>
        <h2 style='color: white; text-align: center; margin: 0;'>📊 Crypto Chart Advisor</h2>
        <p style='color: white; text-align: center; margin: 10px 0 0 0;'>
            Welcome! I'm your visual cryptocurrency analysis sidekick with interactive charts!
        </p>
    </div>
    <div class='system-message'>
        💡 <strong>New Features:</strong> Price charts • Pie charts • Comparisons • Risk analysis • Investment Simulator<br>
        Use the quick action buttons or type your chart requests!
    </div>
    """))

# Display the complete interface
display(HTML("<h1 style='color: #2d3436; text-align: center;'>📈 Cryptocurrency Chart Advisor</h1>"))
display(chat_output)
display(quick_actions)
display(widgets.HBox([message_input, send_button]))

# Usage examples
display(HTML("""
<div style='text-align: center; margin-top: 10px; color: #666; font-size: 12px;'>
    💡 <strong>Chart Examples:</strong> 
    "Price chart for Bitcoin" • "Market pie chart" • "Comparison charts" • "Risk analysis" • "Investment simulator"
</div>
<div style='text-align: center; color: #666; font-size: 12px;'>
    🎯 <strong>Click the chart buttons above for instant visual analysis!</strong>
</div>
"""))

print("✅ Enhanced Chatbot Ready! Now with Interactive Charts and Graphs!")
print("📊 Available Visualizations:")
print("   - Price trend charts (30-day historical data)")
print("   - Sustainability pie charts")
print("   - Market distribution pie charts")
print("   - Multi-metric comparison charts")
print("   - Risk-reward scatter plots")
print("   - Investment simulator")