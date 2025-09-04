# Like and comment bot on foreground

import pyautogui
from time import sleep
import csv
import requests
from bs4 import BeautifulSoup
import pandas as pd
import random


# finds trending hashtags related to previous hashtags
def get_trending_hashtags():
    url = "https://ads.tiktok.com/business/creativecenter/inspiration/popular/hashtag/pad/en"
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        sleep(5)
        soup = BeautifulSoup(response.text, 'html.parser')
        hashtag_elements = soup.select('#hashtagItemContainer > div.CardPc_detail__Y92if.CardPc_padDetail__LqBHu > div.CardPc_title__Cx6Ph > span')

        hashtags = [element.text.strip() for element in hashtag_elements]
        return hashtags
    except requests.RequestException as e:
        print(f"Failed to retrieve data: {e}")
        return []

# saves trending hashtags to csv file
def save_to_csv(hashtags, filename="trending_hashtags.csv"):
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        csv_writer = csv.writer(csvfile)
        csv_writer.writerow(['Hashtag'])

        for hashtag in hashtags:
            csv_writer.writerow([hashtag])

# searches tiktok on trending hashtage out csv file and likes and comments
def search_tiktok(hashtag, comments_list):
    howmany = 10
    howmany2 = 5
    print(hashtag)
    stripped_string = hashtag.lstrip("# ")

    # click to activate tiktok
    pyautogui.click(867,47)

    # click to activate search bar
    pyautogui.click(940,79)
    sleep(1)

    # Type the hashtag in the search bar and press Enter
    pyautogui.write(stripped_string)
    pyautogui.press('enter')
    sleep(2)

    # click to activate 'videos'
    pyautogui.click(1073,119)
    sleep(2)

    # click to activate first video
    pyautogui.click(967,232)
    sleep(2)

    for i in range(int(howmany)):
        print('FOLLOWING:', i)

        # click to follow
        pyautogui.click(1384,100)
        sleep(2)

        for f in range(int(howmany2)):
            print('likes+commented:', f)
            # Pick a random comment
            comment = random.choice(comments_list)
            print(comment)
            # double click to like
            pyautogui.click(903,380)
            pyautogui.click(903,380)
            sleep(1)

            # # comment
            # pyautogui.click(1169,828)
            # sleep(1)
            # # write comment
            # pyautogui.write(comment)
            # sleep(1)
            # # place comment
            # pyautogui.click(1399,825)
            # sleep(3)
            # pyautogui.click(1399,825)

            # Go to next video
            pyautogui.click(1056,460)
            sleep(4)

   # click to go back to home page
    pyautogui.click(710,86)
    sleep(2)
    pyautogui.click(739,80)
    sleep(2)



if __name__ == "__main__":
    # trending_hashtags = get_trending_hashtags()

    # if trending_hashtags:
    #     save_to_csv(trending_hashtags)
    #     print("Trending hashtags saved to trending_hashtags.csv")
    # else:
    #     print("No trending hashtags found.")

    csv_filename = 'trending_hashtags.csv'
    df = pd.read_csv(csv_filename)

    # Read comments from the CSV file
    with open('comments.csv', 'r', newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
    
        # Skip the header row
        next(reader, None)

        # Read all rows into a list
        comments_list = [row[0] for row in reader]
        print(comments_list)

    # Iterate through each row and perform TikTok searches
    for index, row in df.iterrows():
        hashtag = row['Hashtag']
        print(hashtag)
        print(f"Searching for videos with #{hashtag} on TikTok...")
        search_tiktok(hashtag, comments_list)

        # Add a delay between searches to avoid detection
        sleep(10)





# # finds trending hashtages on the Tiktok website
# def get_trending_hashtags():
#     url = "https://ads.tiktok.com/business/creativecenter/inspiration/popular/hashtag/pad/en"
#     headers = {
#         "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
#     }

#     try:
#         response = requests.get(url, headers=headers)
#         response.raise_for_status()
#         sleep(5)
#         soup = BeautifulSoup(response.text, 'html.parser')
#         hashtag_elements = soup.select('#hashtagItemContainer > div.CardPc_detail__Y92if.CardPc_padDetail__LqBHu > div.CardPc_title__Cx6Ph > span')

#         hashtags = [element.text.strip() for element in hashtag_elements]
#         return hashtags
#     except requests.RequestException as e:
#         print(f"Failed to retrieve data: {e}")
#         return []
