#!/usr/bin/env python3
"""
Script to list all available Groq models using the Groq API.
Run this to see which models are currently available.
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    print("❌ Error: GROQ_API_KEY not found in environment variables!")
    print("Please set it in your .env file or export it:")
    print("export GROQ_API_KEY='your_api_key_here'")
    exit(1)

print("🔍 Fetching available Groq models...\n")

# Groq API endpoint for listing models
url = "https://api.groq.com/openai/v1/models"

headers = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    
    data = response.json()
    models = data.get("data", [])
    
    if models:
        print("✅ Available Groq Models:\n")
        print("-" * 80)
        print(f"{'Model ID':<40} {'Created':<20} {'Owned By':<20}")
        print("-" * 80)
        
        for model in models:
            model_id = model.get("id", "N/A")
            created = model.get("created", "N/A")
            owned_by = model.get("owned_by", "N/A")
            print(f"{model_id:<40} {str(created):<20} {owned_by:<20}")
        
        print("-" * 80)
        print(f"\n📊 Total models found: {len(models)}")
        
        # Show recommended models (commonly used ones)
        print("\n💡 Recommended models for your AI Trip Planner:")
        recommended = [
            "llama-3.1-70b-versatile",
            "llama-3.1-8b-instant",
            "llama-3-70b-8192",
            "llama-3-8b-8192",
            "mixtral-8x7b-32768",
            "gemma-7b-it"
        ]
        
        available_recommended = [m for m in recommended if any(m in model.get("id", "") for model in models)]
        
        if available_recommended:
            for model in available_recommended:
                print(f"   ✓ {model}")
        else:
            print("   (Check the list above for available models)")
            
    else:
        print("❌ No models found in the response.")
        print(f"Response: {data}")
        
except requests.exceptions.RequestException as e:
    print(f"❌ Error fetching models: {e}")
    if hasattr(e, 'response') and e.response is not None:
        print(f"Response status: {e.response.status_code}")
        print(f"Response body: {e.response.text}")
except Exception as e:
    print(f"❌ Unexpected error: {e}")


