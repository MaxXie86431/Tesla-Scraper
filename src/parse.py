import json
import os

def parse_car_data(car):
    vin = car.get('VIN', 'N/A')
    model = car.get('Model', 'N/A').upper()
    year = car.get('Year', 'N/A')
    if year == 2022:
        return None
    title_status = car.get('TitleStatus', 'N/A')
    
    if vin != 'N/A':
        model_code = car.get('Model', 'mx')
        title_param = "used" if title_status == "USED" else "new"
        car_url = f"https://www.tesla.com/{model_code}/order/{vin}?titleStatus={title_param}&redirect=no#overview"
    else:
        car_url = "N/A"
    
    warranty = car.get('WarrantyVehicleExpDate', '')[0:10]
    price = car.get('InventoryPrice', None)
    odometer = car.get('Odometer', None)
    odometer_type = car.get('OdometerType', 'Miles')
    discount = car.get('Discount', 0)
    metro_name = car.get("MetroName", "N/A")
    state_province = car.get("StateProvince", "N/A")
    paint_colors = car.get("PAINT", [])
    interior_colors = car.get("INTERIOR", [])
    decor = car.get("DECOR", [])
    cabin_config = car.get("CABIN_CONFIG", [])
    actual_range = car.get("ActualRange", None)
    range_unit = car.get("ActualRangeUnit", "mi")
    adl_opts = car.get("ADL_OPTS", [])
    lexicon_opts = car.get("LexiconDefaultOptions", [])
    flex_opts = car.get("FlexibleOptionsData", [])
    is_demo = car.get("IsDemo", False)
    in_transit = car.get("InTransit", False)
    cpo_status = car.get("CPORefurbishmentStatus", "N/A")
    has_damage = car.get("DamageDisclosure", False)
    
    return {
        "vin": vin,
        "model": model,
        "year": year,
        "title_status": title_status,
        "url": car_url,
        "location": f"{metro_name}, {state_province}",
        "discount": discount,
        "cabin_config": cabin_config,
        "additional_options": adl_opts,
        "included_benefits": [opt.get('name', '') for opt in lexicon_opts],
        "available_upgrades": [(opt.get("name", "Unknown"), opt.get("price", 0)) for opt in flex_opts],
        "is_demo": is_demo,
        "in_transit": in_transit,
        "cpo_status": cpo_status,
        "has_damage": has_damage,
        "price": price,
        "warranty": warranty,
        "odometer": odometer,
        "odometer_type": odometer_type,
        "range": actual_range,
        "range_unit": range_unit,
        "exterior_color": ', '.join(paint_colors) if paint_colors else 'N/A',
        "interior_color": ', '.join(interior_colors) if interior_colors else 'N/A',
        "interior_decor": ', '.join(decor) if decor else 'N/A',
    }

def message(data, changes=None):
    cars = data.get("results", [])
    car_count = 0
    output = []
    
    output.append(f"\n{'='*80}")
    output.append(f"{'='*80}\n")
    
    if changes:
        output.append(f"\n{'='*80}")
        output.append(f"INVENTORY CHANGES")
        output.append(f"{'='*80}\n")
        
        if changes.get('sold_vins'):
            output.append(f"SOLD CARS ({len(changes['sold_vins'])}):")
            for vin in changes['sold_vins']:
                output.append(f"  - VIN: {vin}")
        else:
            output.append("No cars sold")
        
        output.append("")
        
        if changes.get('added_vins'):
            output.append(f"NEW CARS ({len(changes['added_vins'])}):")
            for vin in changes['added_vins']:
                output.append(f"  - VIN: {vin}")
        else:
            output.append("No new cars added")
        
        output.append("")
        
        if changes.get('price_changes'):
            output.append(f"PRICE CHANGES ({len(changes['price_changes'])}):")
            for change in changes['price_changes']:
                output.append(f"VIN: {change['vin']}")
                output.append(f"Old: ${change['old_price']:,} → New: ${change['new_price']:,} (${change['change']:+,})")
        else:
            output.append("No price changes")
        
        output.append(f"\n{'='*80}\n")
    
    all_car_data = []
    new_car_vins = set(changes.get('added_vins', [])) if changes else set()
    new_cars = []
    existing_cars = []

    for car in cars:
        car_data = parse_car_data(car)
        if car_data is None:
            continue
        car_count += 1
        all_car_data.append(car_data)
        
        if car_data['vin'] in new_car_vins:
            new_cars.append(car_data)
        else:
            existing_cars.append(car_data)
    
    def format_car(car_data, car_number):
        lines = []
        lines.append(f"{'='*80}")
        lines.append(f"CAR #{car_number} - VIN: {car_data['vin']}")
        lines.append(f"{'='*80}")
        
        lines.append(f"Link: {car_data['url']}")
        
        if car_data["price"]:
            lines.append(f"Price: ${car_data['price']:,}")
        else:
            lines.append(f"Price: N/A")
        if car_data["warranty"]:
            lines.append(f"Warranty: {car_data['warranty']}")
        else:
            lines.append(f"Warranty: N/A")
        if car_data["year"]:
            lines.append(f"Year: {car_data['year']}")
        else:
            lines.append(f"Year: N/A")
        if car_data["range"]:
            lines.append(f"Range: {car_data['range']} {car_data['range_unit']}")
        else:
            lines.append(f"Range: N/A")
        
        if car_data["odometer"]:
            lines.append(f"Odometer: {car_data['odometer']:,} {car_data['odometer_type']}")
        else:
            lines.append(f"Odometer: N/A")
        
        lines.append(f"Exterior Color: {car_data['exterior_color']}")
        lines.append(f"Interior Color: {car_data['interior_color']}")
        lines.append(f"Interior Decor: {car_data['interior_decor']}")
        lines.append("")
        return lines
    
    counter = 1
    if new_cars:
        output.append(f"\n{'='*80}")
        output.append(f"NEW CARS ({len(new_cars)})")
        output.append(f"{'='*80}\n")
        
        for car_data in new_cars:
            output.extend(format_car(car_data, counter))
            counter += 1
    
    if existing_cars:
        if new_cars:
            output.append(f"\n{'='*80}")
            output.append(f"EXISTING CARS ({len(existing_cars)})")
            output.append(f"{'='*80}\n")
        
        for car_data in existing_cars:
            output.extend(format_car(car_data, counter))
            counter += 1

    output.append(f"{'='*80}")
    output.append(f"End of Inventory")
    output.append(f"{'='*80}\n")
    output.insert(1, f"TESLA INVENTORY - {car_count} Cars Found")
    full_message = '\n'.join(output)
    return full_message
if __name__ == "__main__":
    json_path = os.path.join(os.path.dirname(__file__), 'tesla_inventory.json')
    with open(json_path, "r") as f:
        data = json.load(f)
    message = message(data)
    print(message)
