# This code sample uses the 'requests' library:
# http://docs.python-requests.org
import requests
from requests.auth import HTTPBasicAuth
import os
from dotenv import load_dotenv

url = "https://progressive.atlassian.net/rest/api/3/project/"

# Load values from the .env file
load_dotenv()

API_TOKEN = os.getenv("api_key")

auth = HTTPBasicAuth("suresh.uppalanchi@globaldata.com", API_TOKEN)

headers = {
  "Accept": "application/json"
}

response = requests.request(
   "GET",
   url,
   headers=headers,
   auth=auth
)

me = requests.get("https://progressive.atlassian.net/rest/api/3/myself", headers=headers, auth=auth)
print("Login check:", me.status_code)

if response.status_code == 200:
    projects = response.json()
    print("Projects found:", len(projects))

    # Print each project's key and name
    for project in projects:
        print(project["key"], "-", project["name"])
else:
    print("Error:", response.status_code, response.text)