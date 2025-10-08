#for django signal like : - pre_save,post_save, pre_delete, post_delete
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Teacher


@receiver(post_save, sender=Teacher)
def my_teacher_post_save_handler(sender, instance, created, **kwargs):
    if created:
        print(f"New Teacher instance created: {instance.id}")
    else:
        print(f"Teacher instance updated: {instance.id}")