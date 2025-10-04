from django.db.models import Q
from django.http import Http404, HttpResponseRedirect
from django.shortcuts import get_list_or_404, get_object_or_404, render
from django.views.generic import ListView

from .forms import SearchForm
from .models import Category, Champion, Tag

def index(request):
    '''Displays a list of all champions'''
    # We are assuming this list is not too large (under 30), otherwise it might make sense to paginate
    champion_list = get_list_or_404(Champion.objects.order_by("name"))
    context = {"champion_list": champion_list}
    return render(request, "champions/index.html", context)
    

def champion(request, champion_id: str):
    '''Displays champion info'''
    champion = get_object_or_404(Champion, pk=champion_id)
    context = {"champion": champion}
    return render(request, "champions/champion.html", context)

def search(request):
    '''Search champions based on search term and filters'''
    category_list = get_list_or_404(Category.objects)
    champion_list = get_list_or_404(Champion.objects)
    tag_list = get_list_or_404(Tag.objects)
    # if this is a POST request we need to process the form data
    if request.method == "POST":
        # create a form instance and populate it with data from the request:
        form = SearchForm(request.POST)
        # check whether it's valid:
        if form.is_valid():
            # redirect to a new URL:
            return HttpResponseRedirect("/search_result")
    # if a GET (or any other method) we'll create a blank form
    else:
        form = SearchForm()
    context = {
        "category_list": category_list,
        "champion_list": champion_list,
        "form": form,
        "tag_list": tag_list
    }
    return render(request, "champions/search.html", context)

class SearchResultsView(ListView):
    '''Displays search results as a list of champions with links to their detailed page'''
    model = Champion
    template_name = 'champions/search-results.html'
    
    def get_queryset(self):
        '''Filter champions based on search criteria'''
        search_text = self.request.GET.get("search_text")
        category = self.request.GET.get("category", "")
        tags = self.request.GET.getlist("tags", [])
        object_list = Champion.objects
        # Filter by category
        if category:
            object_list = object_list.filter(
                Q(category__pk__iexact=category)
            )
            print(object_list)
        # Get champions that match all tags
        if tags:
            for tag in tags:
                object_list = object_list.filter(Q(tags__pk__iexact=tag))
        # Search champion name and description with search term
        object_list = object_list.filter(
            Q(name__icontains=search_text) | Q(description__icontains=search_text)
        )
        return object_list.distinct()
