from services.alpha_news_service import AlphaNewsService


service = AlphaNewsService()


news = service.get_news(
    "META"
)


print(len(news))

print(news[:5])