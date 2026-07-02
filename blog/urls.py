from django.urls import path
from . import views
urlpatterns = [
    path("",views.Home.as_view(),name="home"),
    path("post",views.ALL_Posts.as_view(),name="posts"),
    path("readlaterposts",views.readlaterlist.as_view(),name="readlaterposts"),
    path("post/readlater/<slug>",views.readlater.as_view(),name="ReadLater"),
    path("post/<slug>/comments",views.addcomments.as_view(),name="addcomments"),
    path("post/<slug>",views.detailpost.as_view(),name="detailed_post"),
    
]
