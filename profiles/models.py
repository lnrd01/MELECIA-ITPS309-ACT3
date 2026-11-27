from django.db import models


class Profile(models.Model):
    full_name = models.CharField(max_length=100)
    bio = models.CharField(max_length=160, blank=True)
    work = models.CharField(max_length=100, blank=True)
    education = models.CharField(max_length=100, blank=True)
    lives_in = models.CharField(max_length=100, blank=True)
    hometown = models.CharField(max_length=100, blank=True)
    relationship = models.CharField(max_length=50, blank=True)
    profile_picture = models.ImageField(upload_to="profile_pics/", blank=True, null=True)
    cover_photo = models.ImageField(upload_to="cover_photos/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name

    @property
    def initial(self):
        return self.full_name[:1].upper() if self.full_name else "?"


class Post(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="posts")
    content = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.profile.full_name}: {self.content[:30]}"
