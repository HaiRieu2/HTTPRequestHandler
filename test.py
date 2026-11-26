import http.client
import requests
import json
def test_http_connection():
    connection = http.client.HTTPConnection("127.0.0.1", 8080)
    connection.request("GET", "/")
    response = connection.getresponse()
    print(connection.request.type)
    print(response.status, response.reason)
    if response.status == 200:
        data = response.read()
        print(data.decode("utf-8"))
    connection.close()

    response = requests.get("http://127.0.0.1:8080/")
    print(response.status_code)
    print(response.text)
    if response.status_code == 200:
        results = response.json()
        for result in results.items():
            print(result)
        print("Response Headers:")
        for header, value in response.headers.items():
            print(f"{header}: {value}")
        print("Response Headers:")
        for header, value in response.request.headers.items():
            print(f"{header}: {value}")
if __name__ == "__main__":
    test_http_connection()