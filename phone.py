import phonenumbers
from phonenumbers import timezone, geocoder, carrier

raw = input("Enter phone number (E.164 like +17737332173, or 10 digits if US): ").strip()

def parse_number(s: str):
    # If it starts with +, parse as E.164; otherwise assume US (change to your region if needed)
    if s.startswith("+"):
        return phonenumbers.parse(s)
    else:
        return phonenumbers.parse(s, "US")

try:
    phone_obj = parse_number(raw)

    if not phonenumbers.is_possible_number(phone_obj):
        print("❗ That doesn't look like a possible number.")
    elif not phonenumbers.is_valid_number(phone_obj):
        print("❗ The number format is OK, but it's not a valid assigned number.")
    else:
        tz = timezone.time_zones_for_number(phone_obj)
        loc = geocoder.description_for_number(phone_obj, "en")  # often state/city for US
        svc = carrier.name_for_number(phone_obj, "en")           # may be empty due to portability/VoIP

        print("Timezone:", tz if tz else "(unknown)")
        print("Location:", loc if loc else "(unknown)")
        print("Service provider:", svc if svc else "(unknown)")

        # Optional: show normalized formatting
        print("E.164:", phonenumbers.format_number(phone_obj, phonenumbers.PhoneNumberFormat.E164))

except phonenumbers.NumberParseException as e:
    print("❗ Could not parse number:", e)

