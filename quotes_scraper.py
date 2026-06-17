import requests                     # used to open websites and get their data

from bs4 import BeautifulSoup       #imports 4th version of beautifulSoup (read & search HTML easily)

import csv                          # used to save data in Excel like format

import json                         # used to save data in json format

import os                           # check if the file exist or work with the system files

import random                       # Used to pick random items from list

# Base URL of the website to scrape quotes from
base_url = "http://quotes.toscrape.com/page/{}/"

all_quotes = []                     # Empty list to store data

# Step 1: Scrape multiple pages
for page in range(1, 10):              # loop from page 1 to 9, 10 not included

    url = base_url.format(page)        # Creates full url

    response = requests.get(url)       # This sends the request to website and downloads quotes

    soup = BeautifulSoup(response.text, "html.parser")   #converts messy HTML into searchable structure

    quotes = soup.find_all("div", class_="quote")        # Find all quote

    for q in quotes:                                    # Go one by one through each quote block
        text = q.find("span", class_="text").text       # Extracts actual text
        author = q.find("small", class_="author").text  # Finds Author name

        all_quotes.append({                                # stores quotes in list format in memory
            "quote": text,
            "author": author
        })

# Step 2: pick random quotes (this run output)
new_quotes = random.sample(all_quotes, 5)            # select 5 different quates every time the code is run

print("\n Quotes:\n")
for q in new_quotes:
    print(q["quote"], "-", q["author"])              # Print each quote with author


# JSON HISTORY SAVE

json_file = "quotes.json"

# load old data
if os.path.exists(json_file):                               # loads old data if file already exist
    with open(json_file, "r", encoding="utf-8") as file:    # open json file for reading
        try:
            history = json.load(file)                       # Convert json file to python list
        except json.JSONDecodeError:                        # if file is empty or broken start the new list
            history = []
else:                                                       # If file does not exist create empty list
    history = []                                                

history.extend(new_quotes)                          # add new quotes to new data

# save updated history
with open(json_file, "w", encoding="utf-8") as file:           # open file in write mode
    json.dump(history, file, indent=4, ensure_ascii=False)     # save data into json file into readable format

# CSV HISTORY SAVE

csv_file = "quotes.csv"                     # File foe excel style storage

file_exists = os.path.exists(csv_file)      # checks if .csv file already exist

with open(csv_file, "a", newline="", encoding="utf-8") as file:         # open csv file to append node 

    writer = csv.writer(file)               # tool to write csv rows

    # write header (only once)
    if not file_exists:
        writer.writerow(["Quote", "Author"])       #Displays results live

    # Write data to csv
    for q in new_quotes:
        writer.writerow([q["quote"], q["author"]])          #saves each quote as row

print("\n History updated!")