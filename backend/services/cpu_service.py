from backend.api.cpu_api import fetch_cpu_data
import json

# Remove any special characters in strings
def sanitize(text):
    if not isinstance(text, str):
        return text
    special_characters = '"#$%^&*()-+?_=,!<>/'
    return ''.join(c for c in text if c not in special_characters)


# Fetches the raw CPU data and transforms it so that it's clean and organized
def transform_cpu_data():
    response = fetch_cpu_data() # Fetches data from the API
    
    data = json.loads(response) # Loads response in JSON format
        
    specs = []
    seen = set() # Tracks duplicate in memory
    
    """
    - Loop through the dictionary to retrieve each individual object 
    - Use .get() to replace accessing key values directly
    - Prevents one bad data from crashing entire process
    """
      
    for cpu_data in data['cpu']:
        try:
        
            brand = sanitize(cpu_data.get('brand'))
            model = sanitize(cpu_data.get('model'))
            cores = sanitize(cpu_data.get('cores')) or 0
            tdp = sanitize(cpu_data.get('tdp')) or 0
            
            """
                - Convert both base_clock and boost_clock from huge integers to decimals, but in GHz format
                - Example: 2700000000 = 2.7GHz
                - Added conditional checks for CPUs that have no base or boost clock
            """
            base_clock  = round(cpu_data['base_clock']['cycles'] / 1_000_000_000, 1) if cpu_data.get('base_clock') else None
            boost_clock = round(cpu_data['boost_clock']['cycles'] / 1_000_000_000, 1) if cpu_data.get('boost_clock') else None
            
            
            integrated_graphics = cpu_data.get('integrated_graphics') or "None"
            multithreading = cpu_data.get('multithreading') or False
            
            """
                - Fetch both the currency and the actual price of the CPU
                - Conditional check for CPUs that have no price
            """
            currency = cpu_data['price'][0] if cpu_data.get('price') else None
            price = cpu_data['price'][1] if cpu_data.get('price') else None
            
            # Skip records missing critical fields
            if not brand or not model:
                print(f"Skipping — missing brand or model: {cpu_data}")
                continue
            
            """
            - Build a fingerprint to catch duplicates
            - Same brand + model + cores + clocks = Same CPU
            - Different clocks = Different CPU, both are stored
            """
            fingerprint = (brand, model, cores, base_clock, boost_clock)
            if fingerprint in seen:
                print(f"Duplicate skipped: {brand} {model}")
                continue
            else:
                seen.add(fingerprint)
            
            #  # Skip if already in the database
            # if cpu_exists(brand, model, cores, base_clock, boost_clock):
            #     print(f"Already in DB, skipping: {brand} {model}")
            #     continue
            
            cpu = {
                "brand": brand,
                "model": model,
                "cores": cores,
                "base_clock": base_clock,
                "boost_clock": boost_clock,
                "tdp": tdp,
                "integrated_graphics": integrated_graphics,
                "multithreading": multithreading,
                "currency": currency,
                "price": price
            }
            
            specs.append(cpu)
        
        except Exception as e:
            # One bad CPU won't kill the whole pipeline — just skip it
            print(f"Failed to process a CPU, skipping: {e}")
            continue
        
        formatted_specs = json.dumps(specs, indent= 2)
        
        print("Components:", formatted_specs)
    
    return formatted_specs    

transform_cpu_data()