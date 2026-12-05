import requests

url = "https://api.restful-api.dev/objects"

try:
    response = requests.get(url)
    # Raise an exception if the request returned an unsuccessful status code
    response.raise_for_status()

    # Parse and print the JSON response
    objects = response.json()
    print(objects)

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")