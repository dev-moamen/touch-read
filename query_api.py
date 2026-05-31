import shutil

import requests
from prettytable import PrettyTable, TableStyle


def get_query() -> PrettyTable | None:
    COLUMNS, _ = shutil.get_terminal_size()

    while True:
        if (
            query := input("Enter Query, or '\\0' to skip: ")
            .strip()
            .replace(" ", "%20")
        ) == "\\0":
            return None
        response = requests.get(f"https://gutendex.com/books?search={query}")
        if response.json()["results"]:
            break
        else:
            print("Found No Books.")
            continue

    books_table = PrettyTable(("Title", "Author", "Language", "ID"))
    books_table.title = f"Query: {query}"
    books_table.set_style(TableStyle.DOUBLE_BORDER)
    books_table.max_width = COLUMNS // 3
    books_table.junction_char = "+"

    for book in response.json()["results"]:
        if book["authors"] and "name" in book["authors"][0]:
            author = book["authors"][0]["name"]
        else:
            author = "Unknown"
        books_table.add_row(
            [
                book["title"],
                author,
                book["languages"],
                book["id"],
            ],
            divider=True,
        )
    return books_table
    # print(json.dumps(response.json()['results'], indent=2))


def main():
    get_query()


if __name__ == "__main__":
    main()
