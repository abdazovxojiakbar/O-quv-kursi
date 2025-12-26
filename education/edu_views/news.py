from django.shortcuts import render, redirect, get_object_or_404

from education.edu_models.news import News
from education.forms.news import NewsForm


# List (Read)
def news_list(request):
    news = News.objects.order_by('-created_at')
    return render(request, 'news/list.html', {'news': news})

# Create
def news_create(request):
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('news-list')
    else:
        form = NewsForm()
    return render(request, 'news/form.html', {'form': form, 'title': 'Yangi yangilik qo‘shish'})

# Update
def news_update(request, pk):
    news_item = get_object_or_404(News, pk=pk)
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES, instance=news_item)
        if form.is_valid():
            form.save()
            return redirect('news-list')
    else:
        form = NewsForm(instance=news_item)
    return render(request, 'news/form.html', {'form': form, 'title': 'Yangilikni tahrirlash'})

# Delete
def news_delete(request, pk):
    news_item = get_object_or_404(News, pk=pk)
    if request.method == 'POST':
        news_item.delete()
        return redirect('news-list')
    return render(request, 'news/delete.html', {'news': news_item})
