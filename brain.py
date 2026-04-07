# brain.py
import requests

def get_crypto_info(query):
    """Fetch live crypto info from CoinGecko (free API)."""
    try:
        coins = ["bitcoin", "ethereum", "solana", "dogecoin"]
        for coin in coins:
            if coin in query.lower():
                data = requests.get(f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd,inr").json()
                usd = data[coin]["usd"]
                inr = data[coin]["inr"]
                return f"Current price of {coin.title()} is ${usd:,} (~₹{inr:,})."
    except:
        pass
    return None


def get_ai_reply(query):
    """Use free Hugging Face model for AI-like replies."""
    try:
        API_URL = "https://api-inference.huggingface.co/models/facebook/blenderbot-400M-distill"
        headers = {"Authorization": "Bearer hf_DUMMY"}  # no key needed for small requests
        payload = {"inputs": query}
        response = requests.post(API_URL, headers=headers, json=payload, timeout=10)
        data = response.json()
        if isinstance(data, list) and len(data) > 0:
            return data[0]["generated_text"]
        elif "generated_text" in data:
            return data["generated_text"]
    except Exception as e:
        print("AI error:", e)
    return "I'm not sure right now, but I can help you learn crypto!"


def process_command(query: str) -> str:
    """Main chatbot brain combining AI + crypto info."""
    crypto_info = get_crypto_info(query)
    if crypto_info:
        return crypto_info
    
    return get_ai_reply(query)
