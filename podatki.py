import csv
import html

import pandas as pd
import requests
import os


frontpage_url = "https://theskylive.com/planetarium"

## koda za Ljubljano
Ljubljana_GEOID = 3196359

object_directory = "sonce"
csv_filename = "podatki.csv"

def naredi_url(datum, ura, object="sun"):
    return (f"{frontpage_url}?obj={object}&date={datum}&h={ura}&m=00&geoid={Ljubljana_GEOID}")


HEADERS = {"User-Agent": "Mozilla/5.0"}


def download_url_to_string(url):

    try:
        response = requests.get(url)

        if response.status_code  == 200:
            page_content = response.text
            return response.text
        return None
    
    except Exception as e:
        print(f"Nekaj je šlo narobe: {e}")
        return None
    
    
def save_string_to_file(text, directory, filename):

    if text is None:
        return None
    
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, filename)
    with open(path, "w", encoding="utf-8") as file_out:
        file_out.write(text)
    return None


def make_filename(datum, ura):
    return f"{datum}-{ura:02d}.html"


def save_page(datum, ura, directory, object="sun"):
    url = naredi_url(datum, ura, object)
    page_content = download_url_to_string(url)

    if page_content is not None:
        filename = make_filename(datum, ura)

        save_string_to_file(page_content, directory, filename)

        print("Shranjeno:", filename)
