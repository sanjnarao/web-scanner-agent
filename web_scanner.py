import requests
from bs4 import BeautifulSoup

def get_flight_data():
    url = "https://www.skyscanner.com/transport/flights/from/to/nextmonth"
    response = requests.get(url)
    
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # You need to inspect the page structure to find flight details
        flight_prices = soup.find_all('div', {'class': 'price-summary'})
        
        for flight in flight_prices:
            # Extract flight data (price, airline, etc.)
            price = flight.find('span', {'class': 'amount'}).text
            airline = flight.find('span', {'class': 'airline-name'}).text
            print(f"Flight: {airline}, Price: {price}")

if __name__ == '__main__':
    get_flight_data()
