import requests
from newsapi import NewsApiClient
from twilio.rest import Client

ISM_url = "https://stock.indianapi.in/historical_data"
ISM_API_key = "___" #(Use your ISM api key here)

NEWS_API_key = "___" #(Use your news api key here)

Twilio_acc_id = "___" #(Use your twilio account id here)
Twilio_auth_token = "___" #(Use your twilio authentication token here)


STOCK_NAME = "Tata Steel"  #(Enter your stock name here)

ISM_API_response = requests.get(
    url=ISM_url,
    headers={
      "x-api-key":ISM_API_key
    },
    params={
      "stock_name": STOCK_NAME,
      "period": "1m",
      "filter": "price"
    }
)
ISM_API_response.raise_for_status()
data = ISM_API_response.json()

today_close_price = float(data["datasets"][0]["values"][-1][1])
yesterday_close_price =  float(data["datasets"][0]["values"][-2][1])
percent_change = round(((abs(today_close_price-yesterday_close_price))/yesterday_close_price)*100,2)

if percent_change >= 2:

    Rise = "📉"
    if today_close_price>yesterday_close_price:
        Rise = "📈"


    newsapi = NewsApiClient(api_key=NEWS_API_key)

    all_articles = newsapi.get_everything(
        q="Tata Steel",
        sort_by="relevancy",
        language="en",
        page_size=1
    )

    article = all_articles["articles"]

    if not article:
        headline = "No major news found"
        brief = ""
    else:
        headline = article[0]["title"]
        brief = article[0]["description"]


    client = Client(Twilio_acc_id, Twilio_auth_token)
    message = client.messages.create(
        from_='___', #(Use your twilio number here)
        body= f"{STOCK_NAME} {Rise} {percent_change}%\nHeadline: {headline}\nBrief: {brief}",
        to='___' #(Use your number here)
    )
    print(message.status)