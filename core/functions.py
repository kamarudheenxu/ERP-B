# Standard Libraries
import datetime
import random
import string
from random import randint

import requests
from django.apps import apps
from django.conf import settings
from django.core.mail import EmailMultiAlternatives, send_mass_mail
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.template.loader import render_to_string
from django.utils.html import strip_tags

from rest_framework import status
from rest_framework.response import Response

from django.contrib.auth.models import User


def get_auto_id(model):

    auto_id = 1
    try:
        latest_auto_id = model.objects.all().order_by("-date_added")[:1]
        if latest_auto_id.exists():
            auto_id = latest_auto_id[0].auto_id + 1
    except Exception as e:
        pass
    return auto_id


def generate_serializer_errors(args):
    message = ''
    for key, values in args.items():
        error_message = ""
        for value in values:
            error_message += value + ","
        error_message = error_message[:-1]

        message += "%s : %s |" % (key, error_message)
    return message[:-3]


def paginate(instances, request):
    paginator = Paginator(instances, 20)
    page_number = request.GET.get('page')
    instances = paginator.get_page(page_number)

    return instances

def paginate_instances(instances, request):
    page = request.GET.get("page", 1)
    items = request.GET.get("items", 10)

    try:
        page = int(page)
        items = max(1, int(items))
    except (TypeError, ValueError):
        page, items = 1, 10

    paginator = Paginator(instances, items)

    try:
        paginated = paginator.page(page)
    except PageNotAnInteger:
        paginated = paginator.page(1)
    except EmptyPage:
        paginated = paginator.page(paginator.num_pages)

    meta = {
        "current_page": paginated.number,
        "has_next_page": paginated.has_next(),
        "next_page_number": paginated.next_page_number() if paginated.has_next() else None,
        "has_previous_page": paginated.has_previous(),
        "previous_page_number": paginated.previous_page_number() if paginated.has_previous() else None,
        "total_pages": paginator.num_pages,
        "total_items": paginator.count,
        "first_item": paginated.start_index(),
        "last_item": paginated.end_index(),
    }

    return paginated, meta


def generalize_errors(serializers=[], general_errors=[]):
    if not isinstance(serializers, list):
        serializers = [serializers]

    errors = {
        "form_errors": {},
        "general_errors": general_errors
    }

    def process_errors(error_dict, parent_key=""):
        """
        Recursively process errors to handle nested structures.
        """
        for field, messages in error_dict.items():
            # If the field contains a list of errors, process each one
            if isinstance(messages, list):
                for index, item in enumerate(messages):
                    if isinstance(item, dict):  # Nested serializer errors
                        process_errors(item, f"{parent_key}{field}[{index}]")
                    else:
                        key = f"{parent_key}{field}"
                        errors["form_errors"].setdefault(key, []).append(str(item))
            elif isinstance(messages, dict):  # Handle nested dictionary
                process_errors(messages, f"{parent_key}{field}.")

    for serializer in serializers:
        if not serializer.is_valid():
            process_errors(serializer.errors)

    return errors


def check_user_permissions(user, model_name):
    permissions = {
        'can_view': False,
        'can_add': False,
        'can_change': False,
        'can_delete': False
    }

    permissions['can_view'] = user.has_perm(f'view_{model_name}')
    permissions['can_add'] = user.has_perm(f'add_{model_name}')
    permissions['can_change'] = user.has_perm(f'change_{model_name}')
    permissions['can_delete'] = user.has_perm(f'delete_{model_name}')

    return permissions


def generate_abbreviation(name):
    if name:
        parts = name.split()
        abbreviation = ''.join([part[0].upper() for part in parts[:2]])
        return abbreviation
    return None


def generate_random_password(length=10):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))


def increment_id(last_id):
    allowed_letters = [c for c in string.ascii_uppercase if c not in ('I', 'O')]  # 24 letters

    # Find where numeric part starts
    prefix_end_index = 0
    for i, ch in enumerate(last_id):
        if ch.isdigit():
            prefix_end_index = i
            break
    else:
        # No digits found - assume whole prefix, start number 1 with length 4
        default_number_length = 4
        prefix = last_id.upper()
        return f"{prefix}{1:0{default_number_length}d}"

    prefix = last_id[:prefix_end_index].upper()
    number = last_id[prefix_end_index:]

    if not number.isdigit():
        number_length = len(number)
        return f"{prefix}{1:0{number_length}d}"

    number_length = len(number)
    num = int(number)
    max_num = 10**number_length - 1

    if num < max_num:
        return f"{prefix}{num + 1:0{number_length}d}"

    # Number maxed out, increment prefix
    prefix_chars = list(prefix)

    def increment_char(c):
        if c not in allowed_letters:
            return allowed_letters[0], True
        idx = allowed_letters.index(c)
        if idx < len(allowed_letters) - 1:
            return allowed_letters[idx + 1], False
        return allowed_letters[0], True

    carry = True
    for i in reversed(range(len(prefix_chars))):
        if carry:
            new_char, carry = increment_char(prefix_chars[i])
            prefix_chars[i] = new_char
        else:
            break

    if carry:
        # Full rollover: add a new 'A' at the front (in allowed_letters[0])
        prefix_chars = [allowed_letters[0]] + prefix_chars

    new_prefix = ''.join(prefix_chars)
    new_number = 1
    return f"{new_prefix}{new_number:0{number_length}d}"


def generate_unique_id(model, prefix, id_field_name, number_length=5):

    last_id = model.objects.order_by('-auto_id').values_list(id_field_name, flat=True).first()

    if last_id:
        return increment_id(last_id)

    # No instance found with this prefix - start fresh
    return f"{prefix}{1:0{number_length}d}"



# def send_email(notification_type, subject, message):
#     try:
#         notif_type = EmailNotificationType.objects.get(name=notification_type)
#         users = EmailNotificationUser.objects.filter(email_notification_type=notif_type)
#         emails = list(users.values_list('email', flat=True))

#         # Render the HTML email content from the template
#         context = {
#             'subject': subject,
#             'message': message,
#             'current_year': datetime.datetime.now().year,
#         }
#         html_content = render_to_string('email-template.html', context)
#         plain_text = strip_tags(html_content)  # fallback plain text

#         for email in emails:
#             msg = EmailMultiAlternatives(
#                 subject=subject,
#                 body=plain_text,
#                 from_email=settings.DEFAULT_FROM_EMAIL,
#                 to=[email]
#             )
#             msg.attach_alternative(html_content, "text/html")
#             msg.send()

#         return True

#     except EmailNotificationType.DoesNotExist:
#         print(f"Notification type '{notification_type}' not found.")
#         return False
#     except Exception as e:
#         print(f"Error sending emails: {e}")
#         return False