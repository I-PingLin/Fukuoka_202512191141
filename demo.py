import requests
import time
import sys

BASE_URL = "http://localhost:8000"

def check_server():
    try:
        response = requests.get(f"{BASE_URL}/health")
        return response.status_code == 200
    except:
        return False

def show_menu():
    print("\n" + "="*40)
    print("   TronFuture AI Smart Portfolio Demo")
    print("="*40)
    print("1. Chat with AI Assistant (NLP/LLM)")
    print("2. Get Property Recommendations (RecSys)")
    print("3. View Price Forecast (Time Series)")
    print("4. Exit")
    print("="*40)

def main():
    print("Checking if server is running...")
    if not check_server():
        print("Error: FastAPI server is not running on http://localhost:8000")
        print("Please run 'python run.py' in a separate terminal.")
        return

    while True:
        show_menu()
        choice = input("Select an option (1-4): ")

        if choice == '1':
            query = input("Ask anything: ")
            res = requests.post(f"{BASE_URL}/ai/chat?query={query}")
            print(f"\nAI: {res.json()['response']}")
        
        elif choice == '2':
            print("Enter your preferences (1 for interested, 0 for not):")
            p1 = input("Modern Design: ")
            p2 = input("Near Nature: ")
            p3 = input("City Center: ")
            res = requests.get(f"{BASE_URL}/ai/recommendations?pref1={p1}&pref2={p2}&pref3={p3}")
            print("\nTop Recommendations:")
            for r in res.json()['recommendations'][:2]:
                print(f"- {r['name']} (Match Score: {r['score']:.2f})")
        
        elif choice == '3':
            res = requests.get(f"{BASE_URL}/ai/forecast")
            f = res.json()['forecast']
            print(f"\nNext Month Forecast: ${f['predicted_price']}k")
            print(f"Trend: {f['trend']} | Confidence: {f['confidence']}")
        
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")
        
        time.sleep(1)

if __name__ == "__main__":
    main()
