
from django.db import models
from django.conf import settings
from django.contrib.auth.models import User
from PIL import Image
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver


class Portfolio(models.Model):
    LIGHT = 'light'
    DARK = 'dark'
    CUPCAKE = 'cupcake'
    BUMBLEBEE = 'bumblebee'
    EMERALD = 'emerald'
    CORPORATE = 'corporate'
    SYNTHWAVE = 'synthwave'
    RETRO = 'retro'
    CYBERPUNK = 'cyberpunk'
    VALENTINE = 'valentine'
    HALLOWEEN = 'halloween'
    GARDEN = 'garden'
    FOREST = 'forest'
    AQUA = 'aqua'
    LOFI = 'lofi'
    PASTEL = 'pastel'
    FANTASY = 'fantasy'
    WIREFRAME = 'wireframe'
    BLACK = 'black'
    LUXURY = 'luxury'
    DRACULA = 'dracula'
    CMYK = 'cmyk'
    AUTUMN = 'autumn'
    BUSINESS = 'business'
    ACID = 'acid'
    LEMONADE = 'lemonade'
    NIGHT = 'night'
    COFFEE = 'coffee'
    WINTER = 'winter'
    DIM = 'dim'
    NORD = 'nord'
    SUNSET = 'sunset'
    CARAMELLATTE = 'caramellatte'
    ABYSS = 'abyss'
    SILK = 'silk'

    THEMES = (
        (LIGHT, 'Light'),
        (DARK, 'Dark'),
        (CUPCAKE, 'Cupcake'),
        (BUMBLEBEE, 'Bumblebee'),
        (EMERALD, 'Emerald'),
        (CORPORATE, 'Corporate'),
        (SYNTHWAVE, 'Synthwave'),
        (RETRO, 'Retro'),
        (CYBERPUNK, 'Cyberpunk'),
        (VALENTINE, 'Valentine'),
        (HALLOWEEN, 'Halloween'),
        (GARDEN, 'Garden'),
        (FOREST, 'Forest'),
        (AQUA, 'Aqua'),
        (LOFI, 'Lofi'),
        (PASTEL, 'Pastel'),
        (FANTASY, 'Fantasy'),
        (WIREFRAME, 'Wireframe'),
        (BLACK, 'Black'),
        (LUXURY, 'Luxury'),
        (DRACULA, 'Dracula'),
        (CMYK, 'CMYK'),
        (AUTUMN, 'Autumn'),
        (BUSINESS, 'Business'),
        (ACID, 'Acid'),
        (LEMONADE, 'Lemonade'),
        (NIGHT, 'Night'),
        (COFFEE, 'Coffee'),
        (WINTER, 'Winter'),
        (DIM, 'Dim'),
        (NORD, 'Nord'),
        (SUNSET, 'Sunset'),
        (CARAMELLATTE, 'Caramellatte'),
        (ABYSS, 'Abyss'),
        (SILK, 'Silk'),
    )

    theme = models.CharField(max_length=30, default='light', choices= THEMES)
    projects_count = models.IntegerField(default=0)
    certifications_count = models.IntegerField(default=0)
    user = models.OneToOneField(User, on_delete=models.CASCADE,  related_name='portfolio')
    def __str__(self):
        return self.user.username

class Education(models.Model):
    institute = models.CharField(max_length=255)
    start_date = models.DateField()
    end_date = models.DateField()
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE,  related_name='educations')

class Experience(models.Model):
    institute = models.CharField(max_length=255)
    start_date = models.DateField()
    end_date = models.DateField()
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE,  related_name='experiences')
    task_description = models.TextField(max_length=1000)

class Skill(models.Model):
    name = models.CharField(max_length=255)
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE,  related_name='skills')
    def __str__(self):
        return self.name
    
class Language(models.Model):
    language = models.CharField(max_length=255)
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE,  related_name='languages')
    percentage =  models.IntegerField(default=50, null= False, validators= [MaxValueValidator(0),MinValueValidator(100)])

class Certification(models.Model):
    IMAGE_MAX_SIZE = (1200, 850)
    name = models.CharField(max_length=255)
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE,  related_name='certifications')
    institute = models.CharField(max_length=255)
    link = models.CharField(max_length=255, blank= True)
    image = models.ImageField(blank= True)
    def resize_image(self):
        if self.image:
            image = Image.open(self.image)
            image.thumbnail(self.IMAGE_MAX_SIZE)
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.resize_image()

class SocialLink(models.Model):
    LINKEDIN = 'linkedin'
    FACEBOOK = 'facebook'
    X = 'x'  
    INSTAGRAM = 'instagram'

    SOCIAL_NETWORKS = (
        (LINKEDIN, 'LinkedIn'),
        (FACEBOOK, 'Facebook'),
        (X, 'X (anciennement Twitter)'),
        (INSTAGRAM, 'Instagram'),
    )
    social = models.CharField(max_length=30, choices= SOCIAL_NETWORKS, blank= True)
    url = models.CharField(max_length=255)
    def set_network(self):
        url_lower = self.url.lower()

        if "linkedin" in url_lower:
            self.social = SocialLink.LINKEDIN
        elif "facebook" in url_lower:
            self.social = SocialLink.FACEBOOK
        elif "twitter" in url_lower or "x.com" in url_lower:
            self.social = SocialLink.X
        elif "instagram" in url_lower:
            self.social = SocialLink.INSTAGRAM
        else:
            raise ValidationError({"url": "L'URL ne correspond à aucun réseau social pris en charge (LinkedIn, Facebook, X, Instagram)."})


class Project(models.Model):
    ONGOING = 'ongoing'
    COMPLETED = 'completed'

    STATUSES = (
        (ONGOING, 'En Cours'),
        (COMPLETED, 'Terminé' )
    )
    name = models.CharField(max_length=255)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=30, choices=STATUSES, default='completed')
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE,  related_name='projects')
    global_description = models.TextField(max_length=1000)
    images_count = models.IntegerField(default=0)
    def __str__(self):
        return self.portfolio.user.username

class Photo(models.Model):
    IMAGE_MAX_SIZE = (1200, 850)
    project = models.ForeignKey(Project, on_delete=models.CASCADE,  related_name='photos')
    description = models.TextField(max_length=1000)
    image = models.ImageField()
    def resize_image(self):
        image = Image.open(self.image)
        image.thumbnail(self.IMAGE_MAX_SIZE)
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.resize_image()

