from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'Calculations/Home.html')

def login_view(request):
    return render(request, 'Calculations/Login.html')

def register_view(request):
    return render(request, 'Calculations/Register.html')
