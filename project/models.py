from django.db import models
from django.contrib.auth.models import User 

# Create your models here.

class Neighborhood(models.Model):
    ''' Represents a neighborhood in Boston (e.g Southie, Fenway, etc.)'''
    name = models.TextField()
    description = models.TextField()

    '''Return neighborhood name.'''
    def __str__(self): 
        return self.name
    

class Venue(models.Model):
    ''' Represents a place in the neighborhood. '''

    PRICE_RANGE_CHOICES = [
        ('$', '$'),
        ('$$', '$$'),
        ('$$$', '$$$'),
    ]
    name = models.TextField()
    address = models.TextField()
    price_range = models.CharField(
        max_length=3, choices=PRICE_RANGE_CHOICES
    )
    description = models.TextField()
    image = models.ImageField(upload_to='venues/', 
                              blank=True,
                              null=True)
    
    # Each venue belongs to one neighborhood --> FK
    neighborhood = models.ForeignKey(
        Neighborhood, on_delete=models.CASCADE
    )

    # Coordinates to store the geographic location of each venue
    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True
    )

    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True
    )

    def __str__(self):
        '''Return venue name.'''
        return self.name
    

class CrowdReport(models.Model):
    ''' Represents user submitted report of how busy a venue is.'''

    LINE_LENGTH_CHOICES = [
            ('none', 'No Line'),
            ('short', 'Short'),
            ('medium', 'Medium'),
            ('long', 'Long'),
    ]

    CROWD_LEVEL_CHOICES = [
        ('quiet', 'Quiet'),
        ('moderate', 'Moderate'),
        ('busy', 'Busy'),
        ('packed', 'Packed'),
    ]

    # Each crowd report belongs to one venue --> FK
    venue = models.ForeignKey(
        Venue, on_delete=models.CASCADE
    )

    # Each crowd report is submitted by one registered user --> FK
    user = models.ForeignKey(
        User, on_delete=models.CASCADE
    )

    estimated_wait_mins = models.IntegerField()

    line_length = models.CharField(
        max_length=10, choices=LINE_LENGTH_CHOICES
    )

    crowd_level = models.CharField(
        max_length=10, choices=CROWD_LEVEL_CHOICES
    )

    image = models.ImageField(upload_to='venues/', 
                              blank=True,
                              null=True)
    
    timestamp = models.DateTimeField(auto_now_add=True)
    comments = models.TextField(blank=True)

    def __str__(self):
        ''' Return the venue name and crowdlevel for this report.'''
        return self.venue.name + " - " + self.get_crowd_level_display()

class Review(models.Model):
    ''' User's thoughts/comments and review of a venue. '''
    venue = models.ForeignKey(
        Venue, on_delete=models.CASCADE
    )
    user = models.ForeignKey(
        User, on_delete=models.CASCADE
    )

    RATING_CHOICES = [
        (1, '1'),
        (2, '2'),
        (3, '3'),
        (4, '4'),
        (5, '5'),
    ]

    rating = models.IntegerField(choices=RATING_CHOICES)
    comment = models.TextField()
    visit_date = models.DateField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        ''' Returns venue name and rating and review. '''
        return self.venue.name + " - " + str(self.rating) + "/5"
