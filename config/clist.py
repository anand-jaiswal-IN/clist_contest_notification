from config import settings

username = settings.CLIST_USERNAME
api_key = settings.CLIST_API_KEY

account_info = {"username": username, "api_key": api_key}
account_info_query = f"/?username={username}&api_key={api_key}"

base_url = "https://clist.by/api/v4"


def get_complete_uri(endpoint: str, extra_query: dict = {}) -> str:
    """Constructs the complete URI for the API request."""
    uri = base_url + endpoint + account_info_query

    for key, value in extra_query.items():
        uri += f"&{key}={value}"

    return uri
