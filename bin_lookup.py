import requests
import concurrent.futures
from config import API_ENDPOINTS

def country_code_to_flag(code):
    if not code or len(code) != 2:
        return '🏳'
    return ''.join(chr(0x1F1E6 + ord(c) - ord('A')) for c in code.upper())

def fetch_bin_info(card_number):
    def request_api(api_base_url):
        try:
            bin_to_check = card_number.replace(' ', '')[:6]
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36'
            }
            response = requests.get(f"{api_base_url}/{bin_to_check}", headers=headers, timeout=5)
            
            if response.status_code == 429:
                print(f"⏳ Límite alcanzado (429) en: {api_base_url}")
                return None
                
            response.raise_for_status()
            return response.json()
            
        except Exception as e:
            print(f"⚠️ Error en {api_base_url}: {str(e)[:50]}")
            return None

    with concurrent.futures.ThreadPoolExecutor() as executor:
        results = list(executor.map(request_api, API_ENDPOINTS))
    
    for api_data in results:
        if api_data and isinstance(api_data, dict):
            country = api_data.get('country', {})
            bank = api_data.get('bank', {})
            scheme = api_data.get('scheme', '')
            
            if not scheme:
                continue

            # País y bandera
            if isinstance(country, dict):
                country_code = country.get('alpha2', '') or country.get('code', '')
                country_name = country.get('name', 'N/A')
            else:
                country_code = ''
                country_name = str(country) if country else 'N/A'

            flag = country_code_to_flag(country_code)

            # Brand compuesto: TYPE - STANDARD - SCHEME
            card_type = api_data.get('type', '').upper()
            card_brand = scheme.upper()
            brand_parts = [p for p in [card_type, 'STANDARD', card_brand] if p]
            brand = ' - '.join(brand_parts)

            return {
                'scheme': scheme.upper(),
                'brand': brand,
                'bank': bank.get('name', 'Unknown').upper() if isinstance(bank, dict) else 'Unknown',
                'country': country_name.upper(),
                'flag': flag,
                'batch_id': 'B' + card_number.replace(' ', '')[:6],
                'three_d_secure': api_data.get('threeDSecureSupport', False)
            }
    return None
                
