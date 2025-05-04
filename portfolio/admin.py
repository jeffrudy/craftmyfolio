from django.contrib import admin

from .models import Portfolio, Education, Experience, Skill, Language, Certification, SocialLink, Photo, Project


class PortfolioAdmin(admin.ModelAdmin):  
    list_display = ('user','projects_count', 'certifications_count') 

class EducationAdmin(admin.ModelAdmin):  
    list_display = ('portfolio','institute', 'start_date','end_date') 

class ExperienceAdmin(admin.ModelAdmin):  
    list_display = ('portfolio','institute', 'start_date','end_date')   

class LanguageAdmin(admin.ModelAdmin):  
    list_display = ('portfolio','language', 'percentage',)   
class CertificationAdmin(admin.ModelAdmin):  
    list_display = ('portfolio','name','institute', 'link','image')
class SocialAdmin(admin.ModelAdmin):  
    list_display = ('social','url')   

class ProjectAdmin(admin.ModelAdmin):  
    list_display = ('portfolio','name', 'status', 'start_date','end_date')

class PhotoAdmin(admin.ModelAdmin):  
    list_display = ('project','description')


admin.site.register(Portfolio,PortfolioAdmin)
admin.site.register(Education,EducationAdmin)
admin.site.register(Experience,ExperienceAdmin)
admin.site.register(Skill)
admin.site.register(Language,LanguageAdmin)
admin.site.register(Certification,CertificationAdmin)
admin.site.register(SocialLink,SocialAdmin)
admin.site.register(Project,ProjectAdmin)
admin.site.register(Photo,PhotoAdmin)