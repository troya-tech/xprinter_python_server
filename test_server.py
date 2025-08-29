import requests
import json

def test_print_server():
    """Test the print server with different types of requests"""
    
    server_url = "http://localhost:5000"
    
    # Test 1: JSON POST request
    print("Testing JSON POST request...")
    json_data = {
        "text": "Hello from JSON!\nThis is a test receipt.\nThank you for using our service!"
    }
    
    try:
        response = requests.post(f"{server_url}/print", json=json_data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to server. Make sure the server is running.")
        return
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "="*50 + "\n")
    
    # Test 2: Plain text POST request
    print("Testing plain text POST request...")
    text_data = "Hello from plain text!\nThis is another test.\nHave a great day!"
    
    try:
        response = requests.post(f"{server_url}/print", data=text_data, headers={'Content-Type': 'text/plain'})
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "="*50 + "\n")
    
    # Test 3: Health check
    print("Testing health check...")
    try:
        response = requests.get(f"{server_url}/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_print_server()
