from django.shortcuts import render

# Create your views here.
def all_suits(request):
    return render(request, 'ironman/all_suits.html')