
import requests
from bs4 import BeautifulSoup
import os

# Get the directory where this Python file is located
folder_path = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder_path, "quotes.txt")

print("File will be saved at:", file_path)

url = "https://quotes.toscrape.com/"

try:
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        print("Code: 200 - Request successful")

        choice = input("Want to print the data? (y/n): ")

        if choice.lower() == "y":

            soup = BeautifulSoup(response.text, "html.parser")
            quotes = soup.find_all("div", class_="quote")

            # Create the text file
            with open(file_path, "w", encoding="utf-8") as file:

                for quote in quotes:

                    text = quote.find("span", class_="text").text
                    author = quote.find("small", class_="author").text
                    tags = quote.find_all("a", class_="tag")

                    tag_names = []

                    for tag in tags:
                        tag_names.append(tag.text)

                    # Terminal output
                    print(text)
                    print("Author:", author)
                    print("Tags:", ", ".join(tag_names))
                    print("-----------------")

                    # File output
                    file.write(text + "\n")
                    file.write("Author: " + author + "\n")
                    file.write("Tags: " + ", ".join(tag_names) + "\n")
                    file.write("-----------------\n\n")

            print("\nData successfully saved!")
            print("Location:", file_path)

        else:
            print("You chose not to print the data.")

    else:
        print("Request failed. Status code:", response.status_code)

except requests.exceptions.RequestException as e:
    print("Connection error:", e)
