# File: project/urls.py
# Author: Fibie Kalis (fibie@bu.edu), 11/4/2026
# Description: file containing all the URL patterns for the 'project' django app 

from django.urls import path
from . import views 

urlpatterns = [
    path('', views.home, name='home'),
    path('neighborhoods/', views.NeighborhoodListView.as_view(), name='neighborhoods'),
    path('neighborhoods/<int:pk>/', views.NeighborhoodDetailView.as_view(), name='neighborhood'),
    path('venues/', views.VenueListView.as_view(), name='venues'),
    path('venues/<int:pk>/', views.VenueDetailView.as_view(), name='venue'),
    path('venues/<int:venue_pk>/crowd-report/', views.CreateCrowdReportView.as_view(), name='create_crowd_report'),
    path('venues/<int:venue_pk>/review/', views.CreateReviewView.as_view(), name='create_review'),  
]