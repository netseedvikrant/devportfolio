from django.shortcuts import render, get_object_or_404
from .models import Project
from portfolio.models import Portfolio, Skill, Experience, Education

def project_list(request):
    """Display all projects"""
    projects = Project.objects.all()
    featured = Project.objects.filter(featured=True)
    
    context = {
        'projects': projects,
        'featured': featured,
    }
    
    return render(request, 'projects/project_list.html', context)

def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)

    # Show the portfolio of the currently logged-in user (if any)
    portfolio = None
    skills = experiences = education = []

    if request.user.is_authenticated:
        try:
            portfolio = Portfolio.objects.filter(user=request.user).order_by('-id').first()
            skills = Skill.objects.filter(portfolio=portfolio)
            experiences = Experience.objects.filter(portfolio=portfolio)
            education = Education.objects.filter(portfolio=portfolio)
        except Portfolio.DoesNotExist:
            portfolio = None

    context = {
        'project': project,
        'portfolio': portfolio,
        'skills': skills,
        'experiences': experiences,
        'education': education,
    }
    return render(request, 'projects/project_detail.html', context)