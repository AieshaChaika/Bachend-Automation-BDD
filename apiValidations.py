import requests
import json

response = requests.get('http://216.10.245.166/Library/GetBook.php',
             params={'AuthorName':'Rahul Shetty'},)
# print(response.text)
# print(type(response.text))
# dict_response = json.loads(response.text)
# print(dict_response[0]['isbn'])
json_response = response.json()
#print(json_response)
assert response.status_code == 200
#print(response.headers)
assert response.headers['Content-Type'] == 'application/json;charset=UTF-8'
# Retrieve the book details with ISBN RGHCC
for actualBook in json_response:
    if actualBook['isbn'] == 'bcd22322':
        print(actualBook)
        break

expectedBook = {
        "book_name": "Learn Python Automation with Selenium",
        "isbn": "bcd22322",
        "aisle": "22"
    }

assert actualBook == expectedBook















