from django.urls import path

from . import views

app_name = "champions"
urlpatterns = [
    # ex: /champions/
    path("", views.index, name="index"),
    # ex: /champions/5/
    path("<int:champion_id>/", views.champion, name="champion"),
    # ex: /champions/search
    path("search", views.search, name="search"),
    # ex: /champions/search-results
    path("search-results", views.SearchResultsView.as_view(), name="search-results")
]
