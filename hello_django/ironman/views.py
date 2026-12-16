from django.shortcuts import render
from .models import IronManSuit

# Create your views here.
def all_suits(request):
    suits = IronManSuit.objects.all()
    context = {
        'suits': suits
    }
    return render(request, 'ironman/all_suits.html', context)