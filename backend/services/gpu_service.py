from backend.api.gpu_api import fetch_gpu_data
import json

# Remove any special characters in strings
def sanitize(text):
    if not isinstance(text, str):
        return text
    special_characters = '"#$%^&*()-+?_=,!<>/'
    return ''.join(c for c in text if c not in special_characters)

"""
    - Fetches raw GPU data and performs data cleaning
    - Uses the same format as fetching CPU data
"""
def transform_gpu_data():
    try:
        response = fetch_gpu_data()
        data = json.loads(response)

        specs = []
        seen = set()
    
        for gpu_data in data['video-card']:
            try:
                brand = sanitize(gpu_data.get('brand'))
                model = sanitize(gpu_data.get('model'))
                chipset = sanitize(gpu_data.get('chipset'))
                
                vram = gpu_data['vram']['total'] / 1_000_000_000 if gpu_data.get('vram') else None
                core_clock = gpu_data['core_clock']['cycles'] / 1_000_000_000 if gpu_data.get('core_clock') else None
                boost_clock = gpu_data['boost_clock']['cycles'] / 1_000_000_000 if gpu_data.get('boost_clock') else None
                
                color = sanitize(gpu_data.get('color'))
                length = sanitize(gpu_data.get('length'))
                
                currency = gpu_data['price'][0] if gpu_data.get('price') else None
                price = gpu_data['price'][1] if gpu_data.get('price') else None
                
                
                """
                - Build a fingerprint to catch duplicates
                - Same brand + model + chipset + vram + clocks = Same GPU
                - Different clocks = Different GPU, both are stored
                """
                fingerprint = (brand, model, chipset, vram, core_clock, boost_clock)
                if fingerprint in seen:
                    print(f"Duplicate found, skipping: {brand} {model} {chipset}")
                    continue
                else:
                    seen.add(fingerprint)
                
                gpu = {
                    "brand": brand,
                    "model": model,
                    "chipset": chipset,
                    "vram": vram,
                    "core_clock": core_clock,
                    "boost_clock": boost_clock,
                    "color": color,
                    "length": length,
                    "currency": currency,
                    "price": price
                }
                
                specs.append(gpu)
                
            except Exception as e:
                print(f"Failed to process a GPU, skipping: {e}")
                continue
                
        formatted_specs = json.dumps(specs, indent=2)
        print("GPU Components: ", formatted_specs)
        
        return formatted_specs
    
    except Exception as e:
        raise ValueError("Error cleaning Data:", e)

transform_gpu_data()