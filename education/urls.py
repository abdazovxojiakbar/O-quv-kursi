from django.views.generic import TemplateView
from django.urls import path
from education.edu_views import course, group, news


urlpatterns = [

    path('',TemplateView.as_view(template_name="base.html"), name='home'),

    #Courses
    path('course/',course.get_course,name='list-course'),
    path('create/course/',course.create_course,name='create-course'),
    path('detail/<int:pk>/',course.detail_course,name='detail-course'),
    path('update/<int:pk>/',course.update_course,name='update-course'),
    path('delete/<int:pk>/',course.delete_course,name='delete-course'),

    # Groups
    path('group/',group.get_group,name='list-group'),
    path('create/group/',group.create_group,name='create-group'),
    path('group/detail/<int:pk>/',group.detail_group,name='detail-group'),
    path('group/update/<int:pk>/',group.update_group,name='update-group'),
    path('group/delete/<int:pk>/',group.delete_group,name='delete-group'),

    # News
    path('news/', news.news_list, name='news-list'),
    path('news/create/', news.news_create, name='news-create'),
    path('news/update/<int:pk>/', news.news_update, name='news-update'),
    path('news/delete/<int:pk>/', news.news_delete, name='news-delete'),

]
