import subprocess
import json
import os

curl_command = [
    'curl',
    'https://www.tesla.com/inventory/api/v4/inventory-results?query=%7B%22query%22%3A%7B%22model%22%3A%22mx%22%2C%22condition%22%3A%22used%22%2C%22options%22%3A%7B%22Year%22%3A%5B2022%2C2023%2C2024%5D%2C%22PAINT%22%3A%5B%22BLACK%22%2C%22BLUE%22%2C%22SILVER%22%2C%22RED%22%5D%2C%22CABIN_CONFIG%22%3A%5B%22SIX%22%5D%7D%2C%22arrangeby%22%3A%22Price%22%2C%22order%22%3A%22asc%22%2C%22market%22%3A%22US%22%2C%22language%22%3A%22en%22%2C%22super_region%22%3A%22north%20america%22%2C%22PaymentType%22%3A%22cash%22%2C%22paymentRange%22%3A%2230000%2C71000%22%2C%22Odometer%22%3A%225000%2C99000%22%2C%22lng%22%3A-84.3024%2C%22lat%22%3A34.0779%2C%22zip%22%3A%2230009%22%2C%22range%22%3A0%2C%22region%22%3A%22GA%22%7D%2C%22offset%22%3A0%2C%22count%22%3A24%2C%22outsideOffset%22%3A0%2C%22outsideSearch%22%3Afalse%2C%22isFalconDeliverySelectionEnabled%22%3Afalse%2C%22version%22%3Anull%7D',
    '-H', 'accept: */*',
    '-H', 'accept-language: en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7',
    '-b', 'oxpOriUrl=https%3A%2F%2Fwww.tesla.com%2Fteslaaccount; x-correlation-user-id=8714f99e-cbf6-482e-b3cc-43545348bbac; _fbp=fb.1.1759283449046.43313245532666707; has_js=1; _gcl_au=1.1.1393000064.1759283902; buy_flow_locale=en_US; ip_info={"ip":"12.45.79.74","location":{"latitude":34.0779,"longitude":-84.3024},"region":{"longName":"Georgia","regionCode":"GA"},"city":"Alpharetta","country":"United States","countryCode":"US","postalCode":"30009"}; optimizelyEndUserId=oeu1759373920326r0.473697770914869; _ga=GA1.1.1518751592.1759283902; bm_sz=1C13D21D0B26B45D928212F3768011AA~YAAQkchNF33GDZuZAQAAx+Jc1B0+xMFtbOuzF2t9xwDgimq/wk3WyWLy74nQkmjnDzwJQJmIlgZC2A+U95GQmxrPNSNIXOjAI4Lsgma8bq29v65wubLHM3EAmmIV219QP8mm15QuW01nfyYwJ6dzq5j1YJsAo115XqVunOSkiaIjeK+dTGO3w2/SNZOPYEhsAJXhT8/FNNIFZSymEbYXHZym1FwXcPifmWLx/cN6lbsFbGWX0C5B4UTZIMm+4CXvopflYjbft8PkvcU2+52vcNaas2O+iuQQbpIzP6PU7SydiVaLLMeet/91nwSRpeFEe1aKd1TZbjL3llttuVgwka5UxzjaVbNx0KQul3Z9OczhlzuBouJzYpTdCVgEiynDIMNc4cfUVVpYvITO5g==~4405318~3682871; bm_ss=ab8e18ef4e; bm_so=8E6458989F66A2C94259457E268EDFEDD0F9525AF0D7AA62185B892505BE8050~YAAQkchNF8i+EpuZAQAArIaU1AXZwnaN+qdjTNXBdqCQ/vyt9qYvAvVwD8BoKzO7J4a2GNadRYWVP1txSXBWeZbICs7Yx2hm3jy+YjCn2zjfyn1+3fBBBkzbEQGv40UdFTqAcQ35sF7H3zoAcXCVWzeDZq8N6tXnbBceIvR/UGyFSf1fuJMGzzCUs7+uOCtXV3KT/YqwWgOtj97uSchMcIjW1NEsbE0v5YIk+WoAuSNhZl2L8cYlSViqu+9TbCsC3fTIyOMFXgTfDwop/FfRlyy6KNYPlYRIcHpUiHez94vsY1CnuxhuZQh4qwaQFhZ1O0vUUUgWiR6ThzprjyZ9CB1AJGAN/RC3Oh+I36qEhcUqoHpBCtgPhYY3FVSLcpUlCQapEBp9T8au2g6jfgwIAtSjJt+pkCc9ucm9QWqaaGcw3CO2QQVMa2XlHjsyZaMP2oNAGAXPhrqEI+96; bm_lso=8E6458989F66A2C94259457E268EDFEDD0F9525AF0D7AA62185B892505BE8050~YAAQkchNF8i+EpuZAQAArIaU1AXZwnaN+qdjTNXBdqCQ/vyt9qYvAvVwD8BoKzO7J4a2GNadRYWVP1txSXBWeZbICs7Yx2hm3jy+YjCn2zjfyn1+3fBBBkzbEQGv40UdFTqAcQ35sF7H3zoAcXCVWzeDZq8N6tXnbBceIvR/UGyFSf1fuJMGzzCUs7+uOCtXV3KT/YqwWgOtj97uSchMcIjW1NEsbE0v5YIk+WoAuSNhZl2L8cYlSViqu+9TbCsC3fTIyOMFXgTfDwop/FfRlyy6KNYPlYRIcHpUiHez94vsY1CnuxhuZQh4qwaQFhZ1O0vUUUgWiR6ThzprjyZ9CB1AJGAN/RC3Oh+I36qEhcUqoHpBCtgPhYY3FVSLcpUlCQapEBp9T8au2g6jfgwIAtSjJt+pkCc9ucm9QWqaaGcw3CO2QQVMa2XlHjsyZaMP2oNAGAXPhrqEI+96^1760208128861; bm_s=YAAQkchNF1K/EpuZAQAAz4yU1ARDuWcNu/me57+xxT7/A8qTXcykYjD8SOd6l3oLKoWirvnvQSYm7w10rBJbwyemL2YVNf2/RF+NyAFAfmpd/65S0hCOsmNYVe/FTQw8Ydyl+iBPs92qIzEGSyooCxApdlsgTejSk2fyBsZamr70xRL7gL6dHmjaxS5H5VgPfSS94zk3iakYYGp6rWd+w1PoLqQ1nFrvaVdO6cfjcIayogn6TQX9gN9VS4vFWq7vNTM3as8y95ceGFIozehpZZjWNIvP69LffVQI0zDG85zaAqNqYNdk/LD3CbmptDuB0DeVpHgWRi8Dlg4FpDjTbeQWrM+nTvDBsK0ovZxD28ijXBV2cFiYsJyyQB/xu0wcAaX7ypGSBGVYmAJo6R3bd3a/g1q5EGkvpyVTF034OWYNGjZ+QSqUbvenjlY41M1kkWKO44dLHUKsKRPS/s8PqMNlEe4LzoyDxE1rfc1k9DbL1Mmxq1DbacPk+7Bjv1mvrt8UXL7VZ0rzQ3eCnP9WgQz23TdBZSzjHPYVVRhxJ8kMuddz+WuhufweeT3AdvoQZhrDmLg5Fg==; _ga_KFP8T9JWYJ=GS2.1.s1760208091$o25$g1$t1760208130$j21$l0$h0; _abck=328D40581266122C4E1EA45BB3ADC892~0~YAAQkchNF83CEpuZAQAAKLmU1A7tug2L4NwzQXzfVLh48ryeuSIKIbcd0HjoveigjAM0nvInFS8Hqx8AOderkNeJXylde0F93krHpO0uioO6uUpGzjWYNCwZ57NLLjfQSqtxK/48w+4lH1p/TbbViVzzNxIW0VmEfiuOaHicjfYG3aQCXrwNeHyYIXU/V3QVsk6b0IyyE8EJNOBkgEyZM5BLEHzqYasqIrOID1FAysALZChr6N+3l8tqeQgOaqgnksc/NHhIDEMnXvtqVawUfbKyou1l8WIp1uIw3pZGX8W05r6cwajpcC8BL55oXN6cuMEQU7gL0MgKk6NJyf+XLS4uFQilWb+maDvKSUOI+8UvpRLbTuqYyQMCXmt5f0oQz1lQn49HCpnUPqQivo1M6pdN9wR+BomMoWZI31AE7tL3y2EKFi0YADASdWbr39tvlBLE9Y7I2NX/TEe+2NHANj4mYkxgnL0alFRg0WoRJOMKwN93hlVJlkifP5OWvuJpz1PdmWy6JdHn3qp5UxP8QzYAV147eoJGKVaFFMVF/yd9lucnBUWeJPuQA/NZwEFZMkwfYO+9zzgOsZOjHgF6qCtXV3ob7YZIha8ikoQ70u5/rwVfBL6LdL2fLPGqjzBUv6vgt8Gix5sKbfJvny41niWePC4j5wqrqJ06zQRZ9WGIm4vvIQAeEQOhqeQEyRI0micamJFBVkR0b/+EUNBciytHJ6ggnanpJurE+U1psXGKZej+76Wizzg2LI5odHLRYqcZIYat9NcXbnjCDPknpCA0HgfIsbqGbonlfhQ=~-1~-1~1760211717~AAQAAAAE%2f%2f%2f%2f%2fyjecGNUTxwvEdxFEKYTH6eDG5FScN4EM6tDN2VGyQ0ZVyOSkbIx7iF8FktEqtenj+V9YOJpbbroWIId00W0B1Y3RG9pgh6JIFKf~-1',
    '-H', 'priority: u=1, i',
    '-H', 'referer: https://www.tesla.com/inventory/used/mx?PAINT=BLACK,BLUE,SILVER,RED&CABIN_CONFIG=SIX&arrangeby=plh&zip=30009&range=0',
    '-H', 'sec-ch-ua: "Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
    '-H', 'sec-ch-ua-mobile: ?0',
    '-H', 'sec-ch-ua-platform: "macOS"',
    '-H', 'sec-fetch-dest: empty',
    '-H', 'sec-fetch-mode: cors',
    '-H', 'sec-fetch-site: same-origin',
    '-H', 'user-agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36'
]


def curl_scrape():
    try:
        print("Fetching Tesla inventory data...")
        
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
