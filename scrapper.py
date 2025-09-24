import requests
from bs4 import BeautifulSoup

def fetch_housing_platforms():
    """
    Pobiera listę platform mieszkaniowych ze strony internetowej
    Erasmus University Rotterdam (EUR).
    """
    URL = "https://www.eur.nl/en/education/practical-matters/orientation-arrival/housing-international-students/private-market/private-market"
    
    platforms = []
    
    try:
        # Wyślij zapytanie GET, aby pobrać zawartość strony
        response = requests.get(URL, headers={'User-Agent': 'Mozilla/5.0'})
        
        # Sprawdź, czy zapytanie się powiodło
        response.raise_for_status()

        # Użyj BeautifulSoup do sparsowania HTML
        soup = BeautifulSoup(response.content, 'html.parser')

        # Znajdź wszystkie linki (<a>) wewnątrz elementów z klasą 'paragraph--type--text'
        content_sections = soup.find_all('div', class_='paragraph--type--text')
        
        for section in content_sections:
            links = section.find_all('a', href=True)
            for link in links:
                href = link['href']
                text = link.get_text(strip=True)
                if href.startswith('http') and '.' in href and len(text) > 3:
                    platforms.append({'name': text, 'url': href})

        # Usuń duplikaty, zachowując kolejność
        unique_platforms = []
        seen_urls = set()
        for platform in platforms:
            if platform['url'] not in seen_urls:
                unique_platforms.append(platform)
                seen_urls.add(platform['url'])

        return unique_platforms

    except requests.exceptions.RequestException as e:
        print(f"Błąd podczas pobierania strony: {e}")
        return []

if __name__ == '__main__':
    # Ta część pozwala na przetestowanie scrapera bezpośrednio
    scraped_platforms = fetch_housing_platforms()
    if scraped_platforms:
        print("Pomyślnie zescrapowano platformy:")
        for p in scraped_platforms:
            print(f"- {p['name']}: {p['url']}")
    else:
        print("Nie udało się zescrapować platform.")

