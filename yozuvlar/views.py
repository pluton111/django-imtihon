from django.shortcuts import render
from .models import Muallif, Yozuv


def yozuvlar_royxati(request):
    yozuvlar = Yozuv.objects.all()
    context = {
        "yozuvlar": yozuvlar
    }
    return render(request, "yozuvlar.html", context)


def mualliflar_royxati(request):
    mualliflar = Muallif.objects.all()
    context = {
        "mualliflar": mualliflar
    }
    return render(request, "mualliflar.html", context)