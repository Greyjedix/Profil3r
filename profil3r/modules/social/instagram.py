import time
import requests
from profil3r.colors import Colors


class Instagram:
    def __init__(self, config, permutations_list):
        self.delay = config["plateform"]["instagram"]["rate_limit"] / 1000
        self.format = config["plateform"]["instagram"]["format"]
        self.permutations_list = permutations_list

        self.session = requests.Session()
        self.session.headers.update(
            {
                "User-Agent": (
                    "Mozilla/5.0 (X11; Linux x86_64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/124.0 Safari/537.36"
                )
            }
        )
        self.timeout = 10

    def possible_usernames(self):
        possible_usernames = []
        for permutation in self.permutations_list:
            possible_usernames.append(
                self.format.format(permutation=permutation)
            )
        return possible_usernames

    def search(self):
        results = {"accounts": []}
        for username in self.possible_usernames():
            try:
                r = self.session.get(username, timeout=self.timeout)
                if r.status_code == 200:
                    results["accounts"].append({"value": username})
            except requests.RequestException:
                print(
                    Colors.YELLOW
                    + "[instagram] Request failed; continuing…"
                    + Colors.RESET
                )
            time.sleep(self.delay)
        return results
