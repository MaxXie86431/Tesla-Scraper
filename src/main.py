import os
import json
import time
import random
from db import database_update
from parse import message
from curl import curl_scrape
from scrape import scrape
from email_sender import send_email
from db import supabase

def bot_ops():
    #scrape()
    curl_scrape()
    
    json_path = os.path.join(os.path.dirname(__file__), 'tesla_inventory.json')
    with open(json_path, "r") as f:
        data = json.load(f)
    
    db_results = database_update(data)
    changes = {
        'sold_vins': db_results['sold_vins'],
        'added_vins': db_results['added_vins'],
        'price_changes': db_results['price_changes']
    }
    
    result_message = message(data, changes)
    
    if changes['sold_vins'] or changes['added_vins'] or changes['price_changes']:
        send_email(result_message)
    else:
        print("No changes detected, skipping email.")

if __name__ == "__main__":
    start_time = time.time()
    last_run = 0
    max_runtime = 9 * 60 * 60
    estimated_run_interval = 1800
    variance = 300
    
    while time.time() - start_time < max_runtime:
        current_time = time.time()
        
        actual_interval = estimated_run_interval + random.uniform(-variance, variance)
        
        if current_time - last_run >= actual_interval or last_run == 0:
            bot_ops()
            last_run = current_time
        
        time.sleep(1)