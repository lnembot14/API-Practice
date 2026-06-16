import requests

bearer_token = "AAAAAAAAAAAAAAAAAAAAAMLC%2BAEAAAAAqGdSJCt0bz1AU1ZYS3hjdARFrVI%3Df1iobQUuQY2G54ZiCuI8xkH0KYTiq2q0vWFT8ie0Z3i6pYmwut"
url = "https://api.x.com/2/users/by/username/xdevelopers"

headers = {"Authorization": f"Bearer {bearer_token}"}
response = requests.get(url, headers=headers)

print(response.json())