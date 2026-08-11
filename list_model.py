import os
import sys
from dotenv import load_dotenv
from google import genai

def main():
    # Load environment variables from .env file
    load_dotenv()
    
    # Retrieve the API key from environment variable
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY or GEMINI_API_KEY environment variable not found.")
        print("Please set it in your .env file, or set it in your environment.")
        sys.exit(1)
        
    print("Testing connection to Gemini API and listing available models using google-genai SDK...")
    try:
        # Initialize client
        client = genai.Client(api_key=api_key)
        
        # List models
        models = client.models.list()
        print("\nAvailable Models:")
        print("-" * 50)
        for m in models:
            print(f"Name: {m.name}")
            print(f"Display Name: {m.display_name}")
            print(f"Supported Actions: {m.supported_actions}")
            print("-" * 50)
    except Exception as e:
        print(f"\nFailed to connect or retrieve models: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
