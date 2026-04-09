import requests
import datetime

def check_api(url):
    response = requests.get(url)
    status = response.status_code

    if status == 200:
        message = "Success - API is working"
    elif status == 400:
        message = "Error - Bad Request"
    elif status == 401:
        message = "Error - Unauthorized"
    elif status == 403:
        message = "Error - Forbidden"
    elif status == 404:
        message = "Error - API not found"
    elif status == 500:
        message = "Error - Internal server error"
    else:
        message = "Unknown error"

    print(status, message)

    # ✅ Save to file
    with open("logs.txt", "a") as file:
        time = datetime.datetime.now()
        file.write(f"{time} | {url} | {status} | {message}\n")


urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/9999",
    "https://jsonplaceholder.typicode.com/users/1"
]

for url in urls:
    print("\nChecking:", url)
    check_api(url)