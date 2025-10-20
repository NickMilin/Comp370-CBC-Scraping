from bs4 import BeautifulSoup
import re
import requests

url = "https://www.cbc.ca/"

def main():

    
    with open("Comp370-CBC-Scraping/index.html", "r", encoding="utf-8") as file:
        html_content = file.read()


    # response = requests.get(url)
    soup = BeautifulSoup(html_content, "html.parser")

    slider = soup.select_one(".shortsWidget-Nh1GP")
    
    if slider:
        news_elements = slider.find_all("div", class_=re.compile("headlineWrap-"))
        print(news_elements)

        for element in news_elements:
            print(element.text)
    else:
        print("Can't find")



if __name__ == "__main__":
    main()