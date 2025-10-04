from django import forms

from .models import Category, Tag

class SearchForm(forms.Form):
    '''Form used to search champions based on search criteria; empty criteria will return all champions'''
    # Used to filter champions based on name or description matches
    search_text = forms.CharField(label="", max_length=100, widget=forms.TextInput(attrs={'placeholder': "Search a champion"}), required=False)
    # Filter by category
    category = forms.ModelChoiceField(queryset=Category.objects.all(), required=False)
    # Filter by tags
    tags = forms.ModelMultipleChoiceField(queryset=Tag.objects.all(), required=False)
