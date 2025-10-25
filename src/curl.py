import subprocess
import json
import os
import shlex

#this method is much faster but is inconsistent and sometimes gets blocked by bot detection

def load_curl_command():
    curl_file_path = os.path.join(os.path.dirname(__file__), 'curl_command.txt')
    try:
        with open(curl_file_path, 'r') as f:
            curl_string = f.read()
        
        curl_string = curl_string.replace('\\\n', ' ').replace('\n', ' ').strip()
        
        return shlex.split(curl_string)
    except FileNotFoundError:
        print(f"Error: curl_command.txt not found at {curl_file_path}")
        return None
    except Exception as e:
        print(f"Error reading curl_command.txt: {e}")
        return None

def curl_scrape():
    try:
        print("Fetching Tesla inventory data...")
        
        curl_command = load_curl_command()
        if not curl_command:
            return None
        
        result = subprocess.run(
            curl_command,
            capture_output=True,
            text=True,
            check=True
        )
        
        data = json.loads(result.stdout)
        
        json_path = os.path.join(os.path.dirname(__file__), 'tesla_inventory.json')
        with open(json_path, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"Successfully saved cars to tesla_inventory.json")
        return data
        
    except subprocess.CalledProcessError as e:
        print(f"Error executing curl command: {e}")
        print(f"stderr: {e.stderr}")
        return None
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON response: {e}")
        print(f"Response: {result.stdout[:500]}...")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

if __name__ == "__main__":
    curl_scrape()
