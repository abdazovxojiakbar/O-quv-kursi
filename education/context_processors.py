from education.edu_models.news import News

def latest_news(request):
    news = News.objects.order_by('-created_at')[:3]
    return {'latest_news': news}
