import requests

def main():
    print("Hola mundo!!")
    response = requests.get("https://api.github.com")
    print(response.json())

if __name__ == "__main__":
    main()

