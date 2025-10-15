from supabase import create_client
import os
from dotenv import load_dotenv
import json
from parse import parse_car_data

load_dotenv()
url = os.environ['SUPABASE_URL']
key = os.environ['SUPABASE_KEY']
service_key = os.environ.get('SUPABASE_SERVICE_KEY')
supabase = create_client(url, service_key)


def change_cars(old_query, car_list):
    old_cars = old_query.data
    old_vins = {car['vin'] for car in old_cars}
    new_vins = {car['vin'] for car in car_list}
    old_vin_map = {car['vin']: car for car in old_cars}
    new_vin_map = {car['vin']: car for car in car_list}
    def sold_cars():
        sold_vins = old_vins - new_vins
        return sold_vins
    def new_cars():
        added_vins = new_vins - old_vins
        return added_vins
    def changed_price():
        same_vins = old_vins & new_vins
        price_changes = []
        for vin in same_vins:
            if old_vin_map[vin]["price"] != new_vin_map[vin]["price"]:
                price_changes.append({
                    'vin': vin,
                    'old_price': old_vin_map[vin]['price'],
                    'new_price': new_vin_map[vin]['price'],
                    'change': new_vin_map[vin]['price'] - old_vin_map[vin]['price']
                })
        return price_changes
                
    sold_vins = sold_cars()
    added_vins = new_cars()
    price_changes = changed_price()
    return (sold_vins, added_vins, price_changes)

def database_update(data):
    car_list = []
    cars = data.get("results", [])
    for idx, car in enumerate(cars, 1):
        car_data = parse_car_data(car)
        if car_data is None:
            continue
        new_car = {
            "vin": car_data["vin"],
            "price": int(car_data["price"]),
            "warranty": car_data["warranty"],
            "color": car_data["exterior_color"],
            "url": car_data["url"],
            "year": car_data["year"]
        }
        car_list.append(new_car)
        if __name__ == "__main__":
            print(f"Car {idx} Contents: {new_car}")


    old_query = supabase.table("cars").select("*").execute()

    sold_vins, added_vins, price_changes = change_cars(old_query, car_list)

    supabase.table("cars").delete().in_("vin", sold_vins).execute()
    supabase.table("cars").upsert(car_list, on_conflict="vin").execute()
    
    return {
        'car_list': car_list,
        'sold_vins': list(sold_vins),
        'added_vins': list(added_vins),
        'price_changes': price_changes
    }
if __name__ == "__main__":
    json_path = os.path.join(os.path.dirname(__file__), 'tesla_inventory.json')
    with open(json_path, "r") as f:
        data = json.load(f)
    database_update(data)
