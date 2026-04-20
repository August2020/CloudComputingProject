from django.shortcuts import render

def home(request):
    context = {
        "title": "Cloud Computing, Big Data, Social Media",
        "description": "Strona powitalna"
    }
    return render(request, "main/home.html", context)