from django.shortcuts import redirect, render
from .models import IronManSuit, Weapon
from django.shortcuts import get_object_or_404

# Create your views here.
def all_suits(request):
    suits = IronManSuit.objects.all()
    context = {
        'suits': suits
    }
    return render(request, 'ironman/all_suits.html', context)

def suit_details(request, suit_id):
    suit = get_object_or_404(IronManSuit, id=suit_id)
    context = {
        'suit': suit
    }
    return render(request, 'ironman/suit_details.html', context)

def add_weapon(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        suit_id = request.POST.get('suit_id')

        suit = get_object_or_404(IronManSuit, id=suit_id)

        weapon = Weapon.objects.create(name=name, description=description)
        weapon.IronManSuit.add(suit)
        weapon.save()

        return redirect('all_suits')

    suits = IronManSuit.objects.all()
    context = {
        'suits': suits
    }
    return render(request, 'ironman/add_weapons.html', context)