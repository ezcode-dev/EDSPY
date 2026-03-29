import phonenumbers # type: ignore
from phonenumbers import geocoder, carrier, timezone

phone_number = input("Enter a phone number (with country code): ")

try:
    phone = phonenumbers.parse(phone_number)
    country = geocoder.description_for_number(phone, "en")
    service_provider = carrier.name_for_number(phone, "en")
    time_zones = timezone.time_zones_for_number(phone)

    print("\nPhone Number Information")
    print("------------------------")
    print(f"Phone Number: {phone_number}")
    print(f"Country: {country}")
    print(f"Service Provider: {service_provider}")
    print(f"Time Zones: {', '.join(time_zones)}")
except phonenumbers.NumberParseException as e:
    print("Invalid phone number:", e)