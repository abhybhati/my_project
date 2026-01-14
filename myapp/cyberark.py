import requests

CYBERARK_URL = "https://cyberark.company.com/AIMWebService/api/Accounts"

APP_ID = "django_crud_app"

def get_secret(account_name):
    params = {
        "AppID":APP_ID,
        "Query": f"AccountName={account_name}"
    }

    response = requests.get(
        CYBERARK_URL,
        params=params,
        verify=True,
        timeout=5
        )
    response.raise_for_status()
    return response.json()["Content"]