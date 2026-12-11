import requests
import json

url = "https://eportal.incometax.gov.in/iec/servicesapi/getEntity"

payload = {
  "aadhaarNumber": "202372727238",
  "pan": "FVAPK4292J",
  "preLoginFlag": "Y",
  "serviceName": "linkAadhaarPreLoginService"
}

headers = {
  'User-Agent': "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Mobile Safari/537.36",
  'Content-Type': "application/json",
  'Cookie': "6c041baed60b40f7bed31a99a995233c=0dc2f50c223fffb6d07c0bf7f4471fd0"
}

response = requests.post(url, data=json.dumps(payload), headers=headers)

print(response.text)