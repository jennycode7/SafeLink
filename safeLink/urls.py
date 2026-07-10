from django.urls import path
from . import views

urlpatterns = [

    path('incidents/', views.IncidentListCreateView.as_view()),
    path('incidents/<int:pk>/', views.IncidentDetailView.as_view()),

    # SOS
    path('sos/', views.SOSCreateView.as_view()),

    # Safe word
    # path('set-safe-word/', SetSafeWordView.as_view()),
    # path('check-safe-word/', CheckSafeWordView.as_view()),

    # Contacts
    path('contacts/', views.ContactListCreateView.as_view()),
    path('contacts/<int:pk>/', views.ContactDeleteView.as_view()),
    
]