from django.urls import path
from . import views

urlpatterns=[
    path('login/',views.login,name='login'),
    path('catalog/',views.notation,name='home'),
    path('logout/',views.logoutPage,name='logout'),
    path('signup/',views.register,name='signup'),
    path('note/',views.notePage,name='notePage'),
    path('delete/<int:pk>/',views.deletenote,name='deletenote'),
    path('update/<int:pk>/',views.updatenote,name='updatenote'),
]