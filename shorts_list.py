from bs4 import BeautifulSoup
import re

def main():

    with open("index.html", "r", encoding="utf-8") as file:
        html_content = file.read()

    soup = BeautifulSoup(html_content, "html.parser")

    panel = soup.select_one(".newsLineupContainer-qVPFg")
    if panel:
        news_elements = panel.find_all("span", class_=re.compile("headline-"))

        for element in news_elements:
            print(element.text)
    else:
        print("Can't find")



if __name__ == "__main__":
    main()