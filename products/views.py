from django.shortcuts import render, redirect
from django.http.response import Http404, JsonResponse 
from django.urls import reverse
from django.http.request import HttpRequest
from django.views.decorators.http import require_GET, require_POST, require_http_methods
# from .models import Product
# Create your views here.

temp_data=[
    {"id":1, "name":"Pen","price":23.67, "stock":34},
    {"id":2, "name":"Pencil","price":3.56, "stock":50},
    {"id":3, "name":"Sharpner","price":5.89, "stock":56},
    {"id":4, "name":"Eraser","price":27.35, "stock":40},
    {"id":5, "name":"Ruler","price":26.05, "stock":34},
    {"id":6, "name":"Notebook","price":33.15, "stock":24},
    {"id":7, "name":"Stapler","price":13.95, "stock":84},
    {"id":8, "name":"Bottle","price":63.85, "stock":54},
    {"id":9, "name":"Tape","price":43.65, "stock":94},
]
@require_http_methods(["GET","POST"])
def product_list(request: HttpRequest):
    # data = Product.objects.all()

    if request.POST:
        return
    
    data= temp_data[:]

    max_price=request.GET.get("max_price")

    if max_price:
        for i in temp_data:
            if int(i["price"])> int(max_price):
                data.remove(i)

    url= reverse("products:details", kwargs={"pk":5})
    print(url)

    

    context = {
        "products":data,

    }

    return render(
        request,
        "products/product_list.html",
        context
     )

def product_details(request,pk):
    data={}
    for i in temp_data:
        if i["id"]==pk:
            data=i
            break

    if not data:
        return Http404(f"Product with '{pk}' does not exist")
        # return redirect("products:list")
    
    return render(
        request,
        "products/product_details.html",
        {"data" : data},
    )

def product_json(request, pk):
    data={}

    for i in temp_data:
        if i["id"]==pk:
            data=i
            break

    if not data:
        return JsonResponse({
            "error": f"Product with ID: '{pk}' does not exist.",
            "status_code": 404,
        })

    return JsonResponse({
            "id": data["id"],
            "name": data["name"],
            "price": data["price"],
            "stock": data["stock"],
    })

def product_search(request):
    search=request.GET.get("q")
    for i in temp_data:
        if i["name"]==search:
            data=i
            break

    
    return render(
        request,
        "products/product_details.html",
        {"data" : data},
    )

    
    



    
