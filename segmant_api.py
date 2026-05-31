import os
import re
import time

import requests


def get_api(flag="read_first", comment=""):
    with open(f"{os.getcwd()}/final_project/api_key.txt", "a+") as config:
        config.seek(0)
        if flag == "read_first":
            for line in config:
                if api := re.search(r"^x-rapidapi-key: (?P<key>\w+)$", line):
                    api_key = api.group("key")
                    flag = "found"
        if flag != "found":
            api_key = input(f"{comment}x-rapidapi-key: ")
            config.truncate(0)
            config.write(f"x-rapidapi-key: {api_key}")
    return api_key


def get_segmant():
    while True:
        try:
            api_choice = int(
                input(
                    "\nAvailable API Options:-\n1) Rapid API (recommended)\n2) Gutendex API\nAPI of choice: "
                )
            )
        except ValueError:
            print("Please enter a valid integer\n")
            time.sleep(1)
            continue
        if api_choice in [1, 2]:
            break
        else:
            print("Please adhere to the available options\n")
            time.sleep(1)
            pass

    while True:
        try:
            id = int(input("\nBook ID: "))
            if api_choice == 1:
                querystring = {"cleaning_mode": "simple"}
                headers = {
                    "x-rapidapi-key": get_api(),
                    "x-rapidapi-host": "project-gutenberg-free-books-api1.p.rapidapi.com",
                    "Content-Type": "application/json",
                }
                url = f"https://project-gutenberg-free-books-api1.p.rapidapi.com/books/{id}/text"
                while True:
                    try:
                        response = requests.get(
                            url, headers=headers, params=querystring
                        )
                        if response.status_code == 404:
                            raise requests.exceptions.RequestException
                        whole_text = response.json()["text"].splitlines()
                        print(f"\033[1mTitle:\033[0m {response.json()['title']}")
                        break
                    except KeyError:
                        headers["x-rapidapi-key"] = get_api(
                            "write_only", "Invalid API; "
                        )
                        pass
                break
            else:
                url = f"https://gutendex.com/books/?ids={id}"
                response = requests.get(url)
                if response.json()["count"] == 0:
                    raise requests.exceptions.RequestException
                print(f"\033[1mTitle:\033[0m {response.json()['results'][0]['title']}")
                response = requests.get(
                    response.json()["results"][0]["formats"][
                        "text/plain; charset=utf-8"
                    ]
                )
                whole_text = response.text.splitlines()
                break
        except ValueError, requests.exceptions.RequestException:
            print("Book ID Invalid.")
            pass

    while True:
        try:
            while (line_start := int(input("Start Segmant #: "))) > len(whole_text):
                print(f"Number of available segmants: {len(whole_text)}")
                continue
            while (line_count := int(input("Number of Segmants: "))) > min(
                300, len(whole_text) - line_start
            ):
                print(
                    f"Possible number of segmants: {min(333, len(whole_text) - line_start)}"
                )
                continue
            break
        except ValueError:
            print("Please enter an integer.")
            pass

    segmant = "\n".join(whole_text[line_start : line_start + line_count])
    return re.sub(r"\n\n+", "\n", re.sub(r"(?:  +)|(?:\t\t+)", " ", segmant))


def main():
    print(get_segmant())


if __name__ == "__main__":
    main()
