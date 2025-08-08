import time
import requests
from profil3r.colors import Colors


class Twitter:
    def __init__(self, config, permutations_list):
        # Keep existing behavior for delay calculation
        self.delay = config["plateform"]["tiktok"]["rate_limit"] / 1000
        self.format = config["plateform"]["twitter"]["format"]
        self.permutations_list = permutations_list

        # Known Nitter instances (explicit https:// schemes)
        self.nitter_URL = [
            "https://nitter.net/{}",
            "https://nitter.42l.fr/{}",
            "https://nitter.pussthecat.org/{}",
            "https://nitter.nixnet.services/{}",
            "https://nitter.tedomum.net/{}",
            "https://nitter.fdn.fr/{}",
            "https://nitter.kavin.rocks/{}",
            "https://tweet.lambda.dance/{}",
        ]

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

    def get_nitter_instance(self):
        for nitter_instance in self.nitter_URL:
            if not nitter_instance.startswith(("http://", "https://")):
                nitter_instance = "https://" + nitter_instance
            test_url = nitter_instance.format("pewdiepie")
            try:
                r = self.session.get(test_url, timeout=self.timeout)
                if r.status_code == 200:
                    return nitter_instance
            except requests.RequestException:
                continue
        return None

    def search(self):
        twitter_usernames = {"accounts": []}

        nitter_URL = self.get_nitter_instance()
        if not nitter_URL:
            print(
                Colors.YELLOW
                + "[twitter] No reachable Nitter instance; skipping."
                + Colors.RESET
            )
            return twitter_usernames

        for username in self.possible_usernames():
            handle = username.replace("https://twitter.com/", "")
            nitter_formatted_URL = nitter_URL.format(handle)

            try:
                r = self.session.get(nitter_formatted_URL, timeout=self.timeout)
                if r.status_code == 200:
                    twitter_usernames["accounts"].append({"value": username})
            except requests.RequestException:
                print(
                    Colors.YELLOW
                    + "[twitter] Failed to connect to Nitter; continuing…"
                    + Colors.RESET
                )

            time.sleep(self.delay)

        return twitter_usernames
