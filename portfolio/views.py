from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Portfolio, Skill, Experience, Education
from projects.models import Project
from django.contrib.auth.models import User


def portfolio_home(request):
    """
    Simple home page (no portfolio shown here).
    Use Projects page to open the generated portfolio.
    """
    return render(request, 'portfolio/home.html')

@login_required
def my_portfolio_view(request):
    # make sure this user always has exactly one Portfolio
    portfolio, created = Portfolio.objects.get_or_create(user=request.user)

    if request.method == "POST":
        # manually assign POST fields instead of using a form
        portfolio.title = request.POST.get("title", "")
        portfolio.bio = request.POST.get("bio", "")
        portfolio.location = request.POST.get("location", "")
        portfolio.email = request.POST.get("email", "")
        portfolio.phone = request.POST.get("phone", "")
        # add more fields as needed
        portfolio.save()

    return render(request, "portfolio_default.html", {"portfolio": portfolio})

@login_required
def create_portfolio(request):
    portfolio, created = Portfolio.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        # 1. Basic fields
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        title = request.POST.get('title', '').strip()
        about = request.POST.get('about', '').strip()
        location = request.POST.get('location', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()

        github = request.POST.get('github', '').strip()
        linkedin = request.POST.get('linkedin', '').strip()
        twitter = request.POST.get('twitter', '').strip()

        profile_photo = request.FILES.get('profile_photo')

        # 2. Create or update portfolio
        portfolio = Portfolio.objects.create(
            user=request.user,
            first_name=first_name,
            last_name=last_name,
            title=title,
            about=about,
            location=location,
            email=email,
            phone=phone,
            github=github,
            linkedin=linkedin,
            twitter=twitter,
        )
        if profile_photo:
            portfolio.profile_photo = profile_photo
            portfolio.save()


        # 3. Skills
        skills_raw = request.POST.get('skills', '')
        portfolio.skills.all().delete()
        for name in [s.strip() for s in skills_raw.split(',') if s.strip()]:
            Skill.objects.create(
                portfolio=portfolio,
                name=name,
                level='intermediate',
            )

        # 4. Experience
        exp_company = request.POST.get('exp_company', '').strip()
        exp_position = request.POST.get('exp_position', '').strip()
        exp_description = request.POST.get('exp_description', '').strip()
        exp_start_date = request.POST.get('exp_start_date') or None
        exp_end_date = request.POST.get('exp_end_date') or None
        exp_is_current = bool(request.POST.get('exp_is_current'))

        portfolio.experiences.all().delete()
        if exp_company and exp_position:
            Experience.objects.create(
                portfolio=portfolio,
                company=exp_company,
                position=exp_position,
                description=exp_description,
                start_date=exp_start_date,
                end_date=None if exp_is_current else exp_end_date,
                is_current=exp_is_current,
            )

        # 5. Education
        edu_institution = request.POST.get('edu_institution', '').strip()
        edu_degree = request.POST.get('edu_degree', '').strip()
        edu_field = request.POST.get('edu_field', '').strip()
        edu_start_year = request.POST.get('edu_start_year') or 0
        edu_end_year = request.POST.get('edu_end_year') or 0

        portfolio.education.all().delete()
        if edu_institution and edu_degree:
            Education.objects.create(
                portfolio=portfolio,
                institution=edu_institution,
                degree=edu_degree,
                field_of_study=edu_field,
                start_year=edu_start_year,
                end_year=edu_end_year,
            )

        # 6. Create / update ONE Project entry for this portfolio
        project_title = f"{portfolio.first_name} {portfolio.last_name} - Developer Portfolio"
        short_desc = f"{portfolio.title} based in {portfolio.location}"
        full_desc = portfolio.about

        # One project per portfolio
        project, created_proj = Project.objects.get_or_create(
            portfolio=portfolio,  # use portfolio as key
            defaults={
                'title': project_title,
                'description': full_desc,
                'short_description': short_desc[:500],
                'technologies': skills_raw or 'Portfolio',
                'featured': True,
            }
        )

        if not created_proj:
            project.title = project_title
            project.description = full_desc
            project.short_description = short_desc[:500]
            project.technologies = skills_raw or 'Portfolio'
            project.featured = True

        project.save()

        messages.success(request, 'Your portfolio has been saved as a project.')
        return redirect("my_portfolio")

    # GET
    return render(request, "portfolio/create_portfolio.html", {"portfolio": portfolio})

def public_portfolio(request, username):
    user = get_object_or_404(User, username=username)
    portfolio = get_object_or_404(Portfolio, user=user)
    return render(request, "portfolio/portfolio_public.html", {"portfolio": portfolio, "owner": user})




