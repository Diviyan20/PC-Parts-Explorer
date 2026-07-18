from backend.api.motherboard_api import fetch_motherboard_data
from backend.models.motherboard import insert_motherboard_data, get_motherboard_data
import json

class MotherboardService:
    def __init__(self):
        self.seen = set()
    
    def _sanitize(self, text):
        if not isinstance(text, str):
            return text
        
        special_characters = '"#$%^&*()-+?_=,!<>/'
        return ''.join(c for c in text if c not in special_characters)

    def _transform(self, motherboard_data):
        brand = self._sanitize(motherboard_data.get('brand'))
        model = self._sanitize(motherboard_data.get('model'))
        socket = self._sanitize(motherboard_data.get('socket'))
        form_factor = self._sanitize(motherboard_data.get('form_factor'))
        
        ram_slots = motherboard_data.get('ram_slots')
        max_ram = motherboard_data['max_ram']['total'] / 1_000_000_000 if motherboard_data.get('max_ram') else None

        color = motherboard_data['color']

        currency = motherboard_data['price'][0] if motherboard_data.get('price') else None
        price = motherboard_data['price'][1] if motherboard_data.get('price') else None

        return {
            "brand": brand,
            "model": model,
            "socket": socket,
            "form_factor": form_factor,
            "ram_slots": ram_slots,
            "max_ram": max_ram,
            "color": color,
            "currency": currency,
            "price": price
        }
    
    def _is_duplicate(self, motherboard):
        fingerprint = (motherboard['brand'], motherboard['model'], motherboard['socket'], motherboard['form_factor'], 
                       motherboard['ram_slots'], motherboard['max_ram'])

        if fingerprint in self.seen:
            print(f"Duplicate found, skipping {motherboard['brand']} {motherboard['model']}")
            return True
        self.seen.add(fingerprint)
        return False

    def _insert(self, motherboard):
        insert_motherboard_data(motherboard['brand'], motherboard['model'], motherboard['socket'], motherboard['form_factor'], 
                                motherboard['ram_slots'], motherboard['max_ram'], motherboard['color'], motherboard['currency'], 
                                motherboard['price'])
    
    def fetch_data(self):
        data = get_motherboard_data()
        result = []

        for row in data:
            result.append({
                "id": row[0],
                "brand": row[1],
                "model": row[2],
                "socket": row[3],
                "form_factor": row[4],
                "ram_slots": row[5],
                "max_ram": row[6],
                "color": row[7],
                "currency": row[8],
                "price": row[9]

            })
        
        return result

    def run(self):
        response = fetch_motherboard_data()
        data = json.loads(response)

        for motherboard_data in data['motherboard']:
            try:
                motherboard = self._transform(motherboard_data)

                if motherboard is None:
                    continue

                if self._is_duplicate(motherboard):
                    continue
            
                self._insert(motherboard)
            
            except Exception as e:
                print(f"Error processing motherboard data: {e}")
                continue