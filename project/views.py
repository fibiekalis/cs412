# File: project/views.py
# Author: Fibie Kalis (fibie@bu.edu), 12/04/2026
# Views file to support the project application

from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, DeleteView, UpdateView  
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse 
from django.contrib.auth.views import LoginView
from django.db import models

from . models import * 

# Create your views here.

def home(request):
    # simple home view to display home.html template 
    return render(request, 'project/home.html')

# Neighborhood Views 
class NeighborhoodListView(ListView):
    '''Displays all Boston neighborhoods in the app. '''

    model = Neighborhood
    template_name = 'project/neighborhoods.html'
    context_object_name = 'neighborhoods'

class NeighborhoodDetailView(DetailView): 
    '''Display an individual neighborhood and its venues.'''

    model = Neighborhood
    template_name = 'project/neighborhood.html'
    context_object_name = 'neighborhood'

# Venue Views
class VenueListView(ListView):
    '''Displays all venues from the app in Boston.'''

    model = Venue
    template_name = 'project/venues.html'
    context_object_name = 'venues'

    # Feature to search or filter venues 
    def get_queryset(self):
        venues = Venue.objects.all()

        # Search venues by their name
        search_query = self.request.GET.get('search')
        if search_query:
            venues = venues.filter(name__icontains=search_query)

        # Filter venues by neighborhood
        neighborhood_id = self.request.GET.get('neighborhood')
        if neighborhood_id:
            venues = venues.filter(neighborhood__id=neighborhood_id)
        
        # Filter venues by price range 
        price_range = self.request.GET.get('price')
        if price_range:
            venues = venues.filter(price_range=price_range)
        
        return venues 
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Neighborhoods for the filter dropdown
        context['neighborhoods'] = Neighborhood.objects.all()

        # Maintain users current filter selection
        context['search_query'] = self.request.GET.get('search', '')
        context['selected_neighborhood'] = self.request.GET.get('neighborhood', '')
        context['selected_price'] = self.request.GET.get('price', '')

        return context 


class VenueDetailView(DetailView):
    '''Displays an individual venue and its information.'''

    model = Venue
    template_name = 'project/venue.html'
    context_object_name = 'venue'

    def get_context_data(self, **kwargs):
        '''Adds crowd reports and reviews to the template context.'''

        context = super().get_context_data(**kwargs)

        # Get crowd reports, newest first 
        crowd_reports = CrowdReport.objects.filter(
            venue=self.object).order_by('-timestamp')
        
        # Get reviews, newest first 
        reviews = Review.objects.filter(venue=self.object).order_by('-timestamp')

        # Get all crowd reports for this venue, most recent first.
        context['crowd_reports'] = crowd_reports

        context['reviews'] = reviews 

        # Get latest crowd report 
        context['latest_report'] = crowd_reports.first()

        # Get average rating and total reviews 
        context['average_rating'] = reviews.aggregate(models.Avg('rating'))['rating__avg']

        context['total_reviews'] = reviews.count()

        return context 



# Crowd Report Views
class CreateCrowdReportView(LoginRequiredMixin, CreateView):
    '''Allow a logged-in user to create a crowd report.'''

    model = CrowdReport
    template_name = 'project/crowd_report_form.html'

    fields = ['crowd_level', 'estimated_wait_mins', 'line_length', 'comments']

    #temp login
    login_url = '/project/login/'

    def form_valid(self, form):
        '''Associate the crowd report with the venue and user.'''

        venue = Venue.objects.get(pk=self.kwargs['venue_pk'])
        form.instance.venue = venue
        form.instance.user = self.request.user 

        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        '''Add venue to the context for template.'''
        
        context = super().get_context_data(**kwargs)

        # Find venue being reported on
        context['venue'] = Venue.objects.get(pk=self.kwargs['venue_pk'])
        return context 
    
    def get_success_url(self):
        # Redirect to venue's detail page after submitting a crowd report
        return reverse('venue', kwargs={'pk': self.object.venue.pk})

class UpdateCrowdReportView(LoginRequiredMixin, UpdateView):
    '''Allows a user to edit their posted crowd report.'''

    model = CrowdReport
    template_name = 'project/crowd_report_form.html'
    fields = ['crowd_level', 'estimated_wait_mins', 'line_length', 'comments']
    login_url = '/project/login/'

    def get_queryset(self):
        return CrowdReport.objects.filter(user=self.request.user)
    
    def get_success_url(self):
        return reverse('venue', kwargs={'pk': self.object.venue.pk})

class DeleteCrowdReportView(LoginRequiredMixin, DeleteView):
    '''Allows a user to delete a crowd report posted by them.'''

    model = CrowdReport
    template_name = 'project/crowd_report_confirm_delete.html'
    login_url = '/project/login/'

    def get_queryset(self):
        return CrowdReport.objects.filter(user=self.request.user)
    
    def get_success_url(self):
        return reverse('venue', kwargs={'pk': self.object.venue.pk})

# Review Views
class CreateReviewView(LoginRequiredMixin, CreateView):
    '''Allows logged-in users to submit a review for a venue.'''

    model = Review 
    template_name = 'project/review_form.html'
    fields = ['rating', 'comment', 'visit_date']

    login_url = '/project/login/'

    def form_valid(self, form):
        ''' Associate the review with the venue and user. '''

        venue = Venue.objects.get(pk=self.kwargs['venue_pk'])

        # Attach venue and logged in user to the reeview
        form.instance.venue = venue
        form.instance.user = self.request.user

        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        ''' Adds the venue to template context.'''
        context = super().get_context_data(**kwargs)

        # Find venue reviewed 
        context['venue'] = Venue.objects.get(pk=self.kwargs['venue_pk'])
        return context 
    
    def get_success_url(self):
        ''' Redirect to the venue detail page after submitting a review.'''

        return reverse('venue', kwargs={'pk': self.object.venue.pk})
    

class UpdateReviewView(LoginRequiredMixin, UpdateView):
    '''Allow a user to update a review posted by them.''' 

    model = Review
    template_name = 'project/review_form.html'
    fields = ['rating', 'comment', 'visit_date']
    login_url = '/project/login/'

    def get_queryset(self):
        return Review.objects.filter(user=self.request.user)
    
    def get_success_url(self):
        return reverse('venue', kwargs={'pk': self.object.venue.pk})

class DeleteReviewView(LoginRequiredMixin, DeleteView):
    '''Allows user to delete their own review.'''

    model = Review
    template_name = 'project/review_confirm_delete.html'
    login_url = '/project/login/'

    def get_queryset(self):
        return Review.objects.filter(user=self.request.user)
    
    def get_success_url(self):
        return reverse('venue', kwargs={'pk': self.object.venue.pk})
    

class ProjectLoginView(LoginView):
    '''Displays user login page and redirect after succesfull log in'''
    template_name = 'project/login.html'

    def get_default_redirect_url(self):
        return reverse('home')
    

def venue_map(request):
    '''Displays a map that shows all the venues using the saved coordinates.'''

    venues = Venue.objects.exclude(
        latitude__isnull=True
    ).exclude(
        longitude__isnull=True
    ).select_related('neighborhood')

    context = {'venues': venues}

    return render(request, 'project/map.html', context)
    






