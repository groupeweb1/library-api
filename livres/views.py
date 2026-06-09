from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

from rest_framework.response import Response

from .models import Livre
from .serializers import LivreSerializer
from .forms import LivreForm
from .permissions import IsAuthenticatedOrReadOnly
from django.contrib import messages
from django.http import JsonResponse
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

def api_home(request):
    return JsonResponse({
        "message": "Bienvenue dans API Livres",
        "endpoints": [
            "/api/livres/",
            "/api/livres/add/"
        ]
    })
# =========================
# API LIST
# =========================
@api_view(['GET'])
@permission_classes([IsAuthenticatedOrReadOnly])
def api_livres(request):
    livres = Livre.objects.all()
    serializer = LivreSerializer(livres, many=True)
    return Response(serializer.data)


# =========================
# API ADD (LOGIN REQUIRED)
# =========================
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def api_add_livre(request):
    serializer = LivreSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)

    return Response(serializer.errors, status=400)


# =========================
# HOME
# =========================
def home(request):
    return render(request, 'livres/home.html')


# =========================
# LIST PAGE
# =========================
def liste_livres(request):
    livres = Livre.objects.all()
    return render(request, 'livres/liste_livres.html', {'livres': livres})


# =========================
# AJOUTER (LOGIN REQUIRED)
# =========================
@login_required
def ajouter_livre(request):
    form = LivreForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect('liste_livres')
        else:
            print(form.errors)  # 👈 مهم باش نعرفو المشكلة

    return render(request, 'livres/form.html', {'form': form})


# =========================
# MODIFIER (LOGIN REQUIRED)
# =========================
@login_required
def modifier_livre(request, id):
    livre = get_object_or_404(Livre, id=id)

    form = LivreForm(request.POST or None, instance=livre)

    if form.is_valid():
        form.save()
        return redirect('liste_livres')

    return render(request, 'livres/form.html', {'form': form})


# =========================
# SUPPRIMER (LOGIN REQUIRED)
# =========================
@login_required
def supprimer_livre(request, id):
    livre = get_object_or_404(Livre, id=id)
    livre.delete()

    messages.success(request, "📕 Livre supprimé avec succès !")
    return redirect('liste_livres')