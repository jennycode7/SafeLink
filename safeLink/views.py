from django.shortcuts import render
from rest_framework import generics, permissions
from .models import Incident, SOSAlert, Contact, Profile
from .serializers import IncidentSerializer, ContactSerializer, SOSAlertSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated


# Create your views here.

class IncidentListCreateView(generics.ListCreateAPIView):
    queryset = Incident.objects.all().order_by('-created_at')
    serializer_class = IncidentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class IncidentDetailView(generics.RetrieveAPIView):
    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer
    permission_classes = [permissions.IsAuthenticated]



class SOSCreateView(generics.CreateAPIView):
    queryset = SOSAlert.objects.all()
    serializer_class = SOSAlertSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        sos = serializer.save(user=self.request.user)

        # Trigger notification logic
        self.notify_contacts(sos.user)

    def notify_contacts(self, user):
        contacts = user.contact_set.all()

        for contact in contacts:
            print(f"Alert sent to {contact.name} - {contact.phone}")

# class SetSafeWordView(APIView):
#     permission_classes = [IsAuthenticated]

#     def post(self, request):
#         profile, _ = Profile.objects.get_or_create(user=request.user)
#         profile.safe_word = request.data.get("safe_word")
#         profile.save()

#         return Response({"message": "Safe word set"})


class ContactListCreateView(generics.ListCreateAPIView):
    serializer_class = ContactSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Contact.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ContactDeleteView(generics.DestroyAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    permission_classes = [IsAuthenticated]