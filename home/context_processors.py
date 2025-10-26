from django.conf import settings


def project_title(request):
    print("Context processor 'project_title' called.")
    return {"PROJECT_TITLE": settings.PROJECT_TITLE}
