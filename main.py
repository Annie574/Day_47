import os
import requests
import smtplib
from bs4 import BeautifulSoup
from dotenv import load_dotenv


# URL = "https://appbrewery.github.io/instant_pot/"
URL = "https://www.amazon.com/dp/B075CYMYK6?ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6&th=1"
BUY_PRICE = 100

load_dotenv()
user=os.getenv("EMAIL_ADDRESS")
# password=os.getenv("EMAIL_PASSWORD")
smtp = os.getenv("SMTP_ADDRESS")

header = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
    "Accept-Language": "pl-PL,pl;q=0.9,en-US;q=0.8,en;q=0.7"
}
response = requests.get(URL, headers=header)

soup = BeautifulSoup(response.text, "html.parser")
print(soup.prettify())

thing = soup.find(name="span", id="productTitle").getText().strip()

price_whole = soup.find(name="span", class_="a-price-whole").getText()
price_fraction = soup.find(name="span", class_="a-price-fraction").getText()

price = float(price_whole + price_fraction)

if price < BUY_PRICE:
    # print("YES!")

    # ====================== Send the email ===========================
    with smtplib.SMTP(smtp, port=587) as connection:
        connection.starttls()
        connection.login(user=user, password=os.environ["EMAIL_PASSWORD"])
        connection.sendmail(
            from_addr=user,
            to_addrs="",
            msg=f"Subject:Amazon Price Alert!\n\n{thing} is now ${price}\n{URL}".encode("utf-8")
        )

# print(float(price))
# print(soup.prettify())