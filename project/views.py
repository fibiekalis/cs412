# File: project/views.py
# Author: Fibie Kalis (fibie@bu.edu), 12/04/2026
# Views file to support the project application

from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse 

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

class VenueDetailView(DetailView):
    '''Displays an individual venue and its information.'''

    model = Venue
    template_name = 'project/venue.html'
    context_object_name = 'venue'

    def get_context_data(self, **kwargs):
        '''Adds crowd reports and reviews to the template context.'''

        context = super().get_context_data(**kwargs)

        # Get all crowd reports for this venue, most recent first.
        context['crowd_reports'] = CrowdReport.objects.filter(venue=self.object).order_by('-timestamp')
        return context 
    
# Crowd Report Views
class CreateCrowdReportView(LoginRequiredMixin, CreateView):
    '''Allow a logged-in user to create a crowd report.'''

    model = CrowdReport
    template_name = 'project/crowd_report_form.html'

    fields = ['crowd_level', 'estimated_wait_mins', 'line_length', 'comments']

    #temp login
    login_url = 'admin/login/'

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

# Review Views
class CreateReviewView(LoginRequiredMixin, CreateView):
    '''Allows logged-in users to submit a review for a venue.'''

    model = Review 
    template_name = 'project/review_form.html'
    fields = ['rating', 'comment', 'visit_date']

    # temp login
    login_url = '/admin/login/'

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





