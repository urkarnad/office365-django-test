from django.contrib import admin
from django.shortcuts import render
from django.urls import path, include

from django.contrib.auth import logout
from django.shortcuts import redirect


def home(request):
    return render(request, 'home.html')

def logout_view(request):
    logout(request)
    return redirect('/')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('social_django.urls', namespace='social')),
    path('', home),
    path('logout/', logout_view, name='logout'),
]