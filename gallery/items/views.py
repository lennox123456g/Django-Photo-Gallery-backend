from django.shortcuts import render
from django.views.generic import ListView, DetailView #for grneric views
from .models import Item,Photo #Import models


# Create your views here.
#landing page view for showcasing a subset of items to display on a landing page 
def landing_page(request):
    #get a small subset of items to display on  landing page 
    items =Item.objects.all()[:5]
    return render(request,'gallery/landing_page.html',{'items':items})

#listing page #shows all items 
class ItemListView(ListView):
    model =Item #define a model to fetch data from
    template_name = 'gallery/item_list.html' #specify template for the list
    context_object_name = 'items' # Define the context variable to be used in the template

#detail page for each item 
class ItemDetailView(ListView):
    model = Item  # Define model to fetch data from
    template_name = 'gallery/item_detail.html'  # Specify template for item detail page
    context_object_name = 'item'  # Define the context variable to be used in the template

class PhotoDetailView(DetailView):
    model = Photo  # Define model to fetch data from
    template_name = 'gallery/photo_detail.html'  # Specify template for photo detail page
    context_object_name = 'photo'  # Define the context variable to be used in the template
