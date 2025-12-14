from django.contrib import admin
from .models import Portfolio, Skill, Experience, Education

class SkillAdmin(admin.TabularInline):
    model = Skill
    extra = 1


class ExperienceAdmin(admin.TabularInline):
    model = Experience
    extra = 1


class EducationAdmin(admin.TabularInline):
    model = Education
    extra = 1

@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    list_display = ("user", "title", "location")
    inlines = [EducationAdmin, ExperienceAdmin, SkillAdmin]
    search_fields = ('first_name', 'last_name', 'email')