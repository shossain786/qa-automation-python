"""Sign-up rules: tested with cases from data/signups.json."""


def signup_error(user):
    """Return why a sign-up is rejected, or None if it's fine."""
    if not user["name"]:
        return "name is required"
    if "@" not in user["email"]:
        return "email is invalid"
    if user["age"] < 18:
        return "must be 18 or older"
    return None
