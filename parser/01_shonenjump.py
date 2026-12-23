import bs4
import json
import os
import requests

from utils import get_content, get_soup, create_dir, load_json, write_image, save_json

BASE_URL = "https://www.shonenjump.com"
LIST_URL = BASE_URL + "/j/rensai/_list/"


def shonenjump():
    # create image directory
    IMG_DIR = "img"
    create_dir(IMG_DIR)

    ongoing_series = load_json("data/00_ongoing.json")
    completed_series = load_json("data/00_completed.json")

    # store series information: name, abbreviated name and whether it is still ongoing
    all_series = []

    # create icon directory
    ICONS_DIR = os.path.join(IMG_DIR, "icons")
    create_dir(ICONS_DIR)

    def process_series(s, ongoing):
        # abbreviated name
        abbr = s["href"].split("/")[-2]

        # download icon
        img_url = s["src"]
        file_path = os.path.join(ICONS_DIR, abbr + "." + img_url.split(".")[-1])
        print(f"Downloading {file_path}...")
        write_image(img_url, file_path)

        return {
            "name": s["name"],
            "abbr": abbr,
            "ongoing": ongoing,
            "author": s["author"],
        }

    for s in ongoing_series:
        # add series
        series = process_series(s, True)
        all_series.append(series)

    for s in completed_series:
        # add series
        series = process_series(s, False)
        all_series.append(series)

    # save series information
    save_json("data/01_data_jp.json", all_series)

    for series in all_series:
        # create directory for this series
        series_dir = os.path.join(IMG_DIR, series["abbr"])
        create_dir(series_dir)

        current_list_url = LIST_URL + series["abbr"] + "/"

        while current_list_url:
            list_soup = get_soup(get_content(current_list_url))
            ul = list_soup.find("ul", class_="grid")

            # ignore series that hasn't release any volume yet
            if ul.li is None:
                break

            for li in ul.select("li"):
                # skip current volume if it isn't released yet
                if "発売予定" in str(li.p):
                    continue

                # download cover
                img_src = li.img["src"]
                img_url = BASE_URL + img_src
                file_path = os.path.join(series_dir, img_src.rsplit("/", 1)[1])
                print(f"Downloading {file_path}...")
                write_image(img_url, file_path)

            next = list_soup.find("li", class_="_next_")
            next_list_url_tag = next.a if next else None

            if next_list_url_tag is None:
                break
            else:
                current_list_url = BASE_URL + next_list_url_tag["href"]


if __name__ == "__main__":
    shonenjump()
