import bs4
import json
import requests
import time

from utils import get_content, get_soup, save_json, load_json

MANGA_SEARCH_URL = "https://myanimelist.net/manga.php?type=1&q="

# load series information
# if first time, manually copy 01_data_jp.json into 02_data_en.json
all_series = load_json("data/02_data_en.json")

for series in all_series:
    # skip if processed
    processed = series["processed"] if "processed" in series else None
    if processed == True:
        continue

    # search on MyAnimeList
    try:
        query_soup = get_soup(get_content(MANGA_SEARCH_URL + series["name"]))
    except requests.exceptions.HTTPError as err:
        if err.response.status_code == 404:
            series["processed"] = True
            continue
        else:
            print(f"HTTP error {err.response.status_code}: {err}")
            break
    time.sleep(0.7)  # rate limiting

    table = query_soup.find("div", class_="js-categories-seasonal")

    name_en = None
    info_soup = None

    if table:
        table_row_tag = table.tr.next_sibling
        link_tag = table_row_tag.find("a", class_="hoverinfo_trigger fw-b")

        # series name in english
        name_en = link_tag.strong.text
        print(f"{series['name']} | {name_en}")

        # parse series page
        info_url = link_tag["href"]
        info_soup = get_soup(get_content(info_url))
        time.sleep(0.7)  # rate limiting

    else:  # either no results or redirected to series page directly
        # series name in english
        name_en = (
            query_soup.find("span", itemprop="name")
            .find(string=True, recursive=False)
            .strip()
        )

        # happens when no results, fallback to original
        if name_en == "Top":
            name_en = series["name"]

        print(f"{series['name']} | {name_en}")

        info_soup = query_soup

    container = info_soup.find("div", class_="information-block")

    # author
    if container:
        author_tags = container.find("span", class_="author").find_all("a")
        author = ""
        for tag in author_tags:
            author_name = tag["href"].rsplit("/", 1)[1].replace("_", " ")
            author_work = tag.next_sibling.strip()  # story, art or both
            author += author_name + " " + author_work + " "
    else:
        # fallback to original
        author = series["author"]

    print(f"{series['author']} | {author}")

    # update series information
    series["name"] = name_en
    series["author"] = author
    series["processed"] = True

# save updated series information
save_json("data/02_data_en.json", all_series)
