from django.http import HttpResponse

def home(request):
    return HttpResponse("Proyecto Django OK con .env y django-environ 🚀 hola mundo soy el elfra ")
