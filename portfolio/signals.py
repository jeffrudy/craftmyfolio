
from .models import Certification, Project, Photo
from django.dispatch import receiver
from django.db.models.signals import post_save, post_delete








@receiver(post_save, sender=Certification)
def increment_portfolio_certifications(sender, instance, created, **kwargs):
    if created:
        portfolio = instance.portfolio
        portfolio.certifications_count += 1
        portfolio.save()

@receiver(post_delete, sender=Certification)
def decrement_portfolio_certifications(sender, instance, **kwargs):
    portfolio = instance.portfolio
    portfolio.certifications_count -= 1
    portfolio.save()


@receiver(post_save, sender=Project)
def increment_portfolio_projects(sender, instance, created, **kwargs):
    if created:
        portfolio = instance.portfolio
        portfolio.projects_count += 1
        portfolio.save()

@receiver(post_delete, sender=Project)
def decrement_portfolio_certifications(sender, instance, **kwargs):
    portfolio = instance.portfolio
    portfolio.projects_count -= 1
    portfolio.save()

@receiver(post_save, sender=Photo)
def increment_project_images(sender, instance, created, **kwargs):
    if created:
        project = instance.project
        project.images_count += 1
        project.save()

@receiver(post_delete, sender=Photo)
def decrement_project_images(sender, instance, **kwargs):
        project = instance.project
        project.images_count -= 1
        project.save()



