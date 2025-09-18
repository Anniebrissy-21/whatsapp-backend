from django.db import models
from django.contrib.auth.models import User


class Contact(models.Model):
    """Represents a user/contact in the chat app"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="contact")
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    status_message = models.CharField(max_length=255, blank=True, null=True)
    profile_picture = models.ImageField(upload_to="profiles/", blank=True, null=True)

    def __str__(self):
        return self.user.username


class Chat(models.Model):
    """Chat thread between users (1-to-1 or group)"""
    is_group = models.BooleanField(default=False)
    name = models.CharField(max_length=100, blank=True, null=True)  # group name
    participants = models.ManyToManyField(Contact, related_name="chats")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.is_group:
            return f"Group: {self.name}"
        return f"Chat {self.id}"


class Message(models.Model):
    """Messages inside a chat thread"""
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE, related_name="messages")
    sender = models.ForeignKey(Contact, on_delete=models.CASCADE, related_name="messages_sent")
    content = models.TextField(blank=True, null=True)
    file = models.FileField(upload_to="chat_files/", blank=True, null=True)  # images/docs
    timestamp = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.sender.user.username}: {self.content[:20]}"


class TemplateMessage(models.Model):
    """WhatsApp-style template messages"""
    name = models.CharField(max_length=100)
    content = models.TextField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name="templates")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
