from django.db import models
from django.contrib.auth.models import User
from datetime import date
from django.core.validators import MinValueValidator, MaxValueValidator

class Membership(models.Model):
    FREE = 'free'
    PREMIUM = 'premium'
    ONGOING = 'ongoing'
    CANCELED = 'canceled'
    COMPLETED = 'completed'
    MEMBERSHIP_CHOICES = (
        (FREE, 'Gratuit'),
        (PREMIUM, 'Premium'),
    )

    STATUSES = (
        (ONGOING, 'En Cours'),
        (CANCELED, 'Annulé'),
        (COMPLETED, 'Terminé' )
    )

    name = models.CharField(max_length=30, choices=MEMBERSHIP_CHOICES,  default='free')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True,  related_name='memberships')
    status = models.CharField(max_length=30, choices=STATUSES, default='ongoing')
    number_of_project = models.IntegerField(default=3, null= False, validators= [MaxValueValidator(20),MinValueValidator(3)])
    seo = models.BooleanField(default= False)
    stats_available = models.BooleanField(default= False)
    amount = models.DecimalField(max_digits= 10, decimal_places= 2,default=0.00)
    start_date = models.DateField(default=date.today)
    end_date = models.DateField(null = True)
    priority_support = models.BooleanField(default= False)
    images_per_project = models.IntegerField(default=3, null= False, validators= [MaxValueValidator(20),MinValueValidator(3)])
    number_of_projects = models.IntegerField(default=3, null= False, validators= [MaxValueValidator(20),MinValueValidator(3)])
    number_of_certifications = models.IntegerField(default=1, null= False, validators= [MaxValueValidator(20),MinValueValidator(1)])
    @property
    def active_memberships(self):
        return self.memberships.filter(status=Membership.ONGOING, name = Membership.PREMIUM)   
    
    def set_params(self):
        if self.name == Membership.PREMIUM:
            self.number_of_project = 20
            self.stats_available = True
            self.seo = True
            self.priority_support = True
            self.images_per_project = 20
            self.number_of_projects = 20
            self.number_of_certifications =20
    def save(self, *args, **kwargs):
        self.set_params
        super().save(*args, **kwargs)
   
 