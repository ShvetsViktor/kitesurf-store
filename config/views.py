from django.contrib.staticfiles import finders
from django.shortcuts import render

from products.models import Category


def home(request):
    """Render the public homepage with product categories."""
    categories = Category.objects.all()

    for category in categories:
        image_path = f"images/categories/{category.slug}.webp"
        category.image_path = (
            image_path if finders.find(image_path) else None
        )

    return render(
        request,
        "home.html",
        {"categories": categories},
    )
