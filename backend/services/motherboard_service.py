from backend.api.motherboard_api import fetch_motherboard_data
import json

# Remove any special characters in strings
def sanitize(text):
    if not isinstance(text, str):
        return text
    special_characters = '"#$%^&*()-+?_=,!<>/'
    return ''.join(c for c in text if c not in special_characters)

def transform_motherboard_data():
    response = fetch_motherboard_data()
    data = json.loads(response)

    specs = []
    seen = set()
    try:

        for motherboard_data in data['motherboard']:
            try:
                brand = sanitize(motherboard_data.get('brand'))
                model = sanitize(motherboard_data.get('model'))
                socket = sanitize(motherboard_data.get('socket'))
                form_factor = sanitize(motherboard_data.get('form_factor'))

                ram_slots = motherboard_data.get('ram_slots')
                max_ram = motherboard_data['max_ram']['total'] / 1_000_000_000 if motherboard_data.get('max_ram') else None

                color = motherboard_data['color']

                currency = motherboard_data['price'][0] if motherboard_data.get('price') else None
                price = motherboard_data['price'][1] if motherboard_data.get('price') else None

                fingerprint = (brand, model, socket, form_factor, ram_slots, max_ram)
                if fingerprint in seen:
                    print(f"Duplicate found, skipping: {brand} {model}")
                    continue
                else:
                    seen.add(fingerprint)
                
                motherboard = {
                    "brand": brand,
                    "model": model,
                    "socket": socket,
                    "form_factor": form_factor,
                    "ram_slots" : ram_slots,
                    "max_ram" : max_ram,
                    "color": color,
                    "currency" : currency,
                    "price": price
                }
            
                specs.append(motherboard)
            
            except Exception as e:
                print(f"Failed to process a GPU, skipping: {e}")
                continue
        
        formatted_specs = json.dumps(specs, indent=2)
        print(f"Motherboard Components:{formatted_specs}")
        return formatted_specs
    
    except Exception as e:
        raise ValueError("Error cleaning data:", e)

transform_motherboard_data()