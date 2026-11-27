from django import forms

from .models import Post, Profile

MAX_IMAGE_MB = 5


def _check_image(image):
    """Reject images bigger than MAX_IMAGE_MB."""
    if image and hasattr(image, "size") and image.size > MAX_IMAGE_MB * 1024 * 1024:
        raise forms.ValidationError(f"Image is too big. Max size is {MAX_IMAGE_MB} MB.")
    return image


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            "full_name", "bio", "work", "education",
            "lives_in", "hometown", "relationship",
            "profile_picture", "cover_photo",
        ]
        widgets = {
            "profile_picture": forms.FileInput(attrs={"accept": "image/*", "data-preview": "avatar-preview"}),
            "cover_photo": forms.FileInput(attrs={"accept": "image/*", "data-preview": "cover-preview"}),
        }

    def clean_profile_picture(self):
        return _check_image(self.cleaned_data.get("profile_picture"))

    def clean_cover_photo(self):
        return _check_image(self.cleaned_data.get("cover_photo"))


class PhotoForm(forms.ModelForm):
    """Quick upload from the profile page (camera buttons)."""

    class Meta:
        model = Profile
        fields = ["profile_picture", "cover_photo"]

    def clean_profile_picture(self):
        return _check_image(self.cleaned_data.get("profile_picture"))

    def clean_cover_photo(self):
        return _check_image(self.cleaned_data.get("cover_photo"))


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["content"]
        widgets = {
            "content": forms.Textarea(attrs={"rows": 2, "placeholder": "What's on your mind?"}),
        }
