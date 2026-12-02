from rest_framework import status as http_status
from rest_framework.response import Response

# from phonenumbers import geocoder
# import phonenumbers
# from phonenumbers import PhoneNumberFormat

from core.functions import generalize_errors


def api_response(message="", status=http_status.HTTP_200_OK, data=None, serializer=None, general_errors=None):

    is_error = http_status.is_client_error(status) or http_status.is_server_error(status)

    response = {
        "status": status,
        "message": {
            "title": "Failed" if is_error else "Success",
            "body": "An error occurred" if is_error else message,
        }
    }

    errors = {"form_errors": {}, "general_errors": []}

    if serializer is not None:
        def flatten_errors(error_dict, prefix=""):
            for field, value in error_dict.items():
                key = f"{prefix}{field}"
                if isinstance(value, dict):
                    flatten_errors(value, f"{key}.")
                elif isinstance(value, list):
                    for item in value:
                        if isinstance(item, dict):
                            flatten_errors(item, f"{key}.")
                        else:
                            errors["form_errors"].setdefault(key, []).append(str(item))

        flatten_errors(serializer.errors)

    if general_errors:
        if isinstance(general_errors, list):
            errors["general_errors"].extend(general_errors)
        else:
            errors["general_errors"].append(str(general_errors))

    if is_error:
        response["errors"] = errors

    if data is not None:
        response["data"] = data

    return Response(response, status=status)


def api_response_data(message, status_code, data=None):
    """ Generate a common response format. """
    response_data = {
        "status_code": status_code,
        "message": {
            "title": "Success" if status_code == 200 else "Failed",
            "body": message if status_code == 200 else "An Error Occurred",
        },
    }
    if status_code != 200:
        if isinstance(message, str):
            response_data['errors'] = generalize_errors(general_errors=[message])
        elif isinstance(message, list):
            response_data['errors'] = generalize_errors(general_errors=message)
        else:
            response_data['errors'] = message

    if data != None:
        response_data = response_data | data

    if status_code == 200:
        return Response(response_data, status=http_status.HTTP_200_OK)
    elif status_code == 201:
        return Response(response_data, status=http_status.HTTP_201_CREATED)
    elif status_code == 404:
        return Response(response_data, status=http_status.HTTP_404_NOT_FOUND)
    else:
        return Response(response_data, status=http_status.HTTP_202_ACCEPTED)


def country_code_to_flag(country_code):
    """
    Generate country flag using code
    """
    return ''.join(chr(127397 + ord(char)) for char in country_code.upper())


# def get_phone_number_details(phone_number):
#     """
#     Get full details of phone number.
#     """
#     try:
#         formatted_number = phonenumbers.format_number(phone_number, PhoneNumberFormat.E164)
#         region_code = phonenumbers.region_code_for_number(phone_number)
#         phone_code = f'+{phone_number.country_code}'
#         phone_number_length = len(formatted_number) - len(phone_code)
#         name = geocoder.country_name_for_number(phone_number, 'en')
#         region = geocoder.description_for_number(phone_number, 'en')
#         flag = country_code_to_flag(region_code)
#         phone_number_without_code = formatted_number[len(phone_code):]

#         # If the geocoder doesn't provide a country name, query the Country model
#         if not name and phone_code not in ["+290",]:
#             country = Country.objects.filter(country_code=region_code, is_active=True, is_deleted=False).first()
#             if country:
#                 name = country.name
#                 region = country.region
#                 flag = country.flag.url if country.flag else ""
#                 # flag = country.emoji or (country.flag.url if country.flag else "")
#                 phone_number_length = country.phone_number_length or phone_number_length

#         return {
#             "name": name,
#             "country_code": region_code,
#             "web_code": region_code,
#             "region": region,
#             "flag": flag,
#             "phone_code": phone_code,
#             "phone_number_length": phone_number_length,
#             "phone_number": phone_number_without_code
#         }
#     except Exception as e:
#         return {
#             "name": "",
#             "country_code": "",
#             "web_code": "",
#             "region": "",
#             "flag": "",
#             "phone_code": "",
#             "phone_number_length": "",
#             "phone_number": None
#         }