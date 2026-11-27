from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import PhotoForm, PostForm, ProfileForm
from .models import Post, Profile


def get_profile():
    """This activity has a single profile. Create a default one on first visit."""
    profile = Profile.objects.first()
    if profile is None:
        profile = Profile.objects.create(
            full_name="Your Name",
            bio="Write something about yourself...",
        )
    return profile


def profile_view(request):
    profile = get_profile()
    context = {
        "profile": profile,
        "posts": profile.posts.all(),
        "post_form": PostForm(),
    }
    return render(request, "profiles/profile.html", context)


def edit_profile(request):
    profile = get_profile()
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect("profile")
    else:
        form = ProfileForm(instance=profile)
    return render(request, "profiles/edit_profile.html", {"form": form, "profile": profile})


@require_POST
def update_photo(request):
    """Handles the camera buttons on the profile page."""
    profile = get_profile()
    form = PhotoForm(request.POST, request.FILES, instance=profile)
    if form.is_valid():
        form.save()
        messages.success(request, "Photo updated.")
    else:
        for errors in form.errors.values():
            for error in errors:
                messages.error(request, error)
    return redirect("profile")


@require_POST
def create_post(request):
    profile = get_profile()
    form = PostForm(request.POST)
    if form.is_valid():
        post = form.save(commit=False)
        post.profile = profile
        post.save()
        messages.success(request, "Post shared.")
    return redirect("profile")


@require_POST
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.delete()
    messages.success(request, "Post deleted.")
    return redirect("profile")
