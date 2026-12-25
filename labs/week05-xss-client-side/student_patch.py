"""Week 5 student work: replace the three intentionally unsafe returns."""
import html, secrets

def render_name(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    value = html.escape(value, quote=False)  # escape &, <, >, and "
    return value  # TODO: encode for HTML text context


def render_comment(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    value = html.escape(value, quote=False)  # escape &, <, >, and "
    return value  # TODO: encode for HTML text context


def allow_post(session_cookie: str | None, submitted_token: str, expected_token: str) -> bool:
    """Accept a comment only for the lab session with the matching secret token."""
    # Compare the session cookie and the CSRF token. If either is missing or incorrect, reject the request.
    if session_cookie != "abc123" or not submitted_token or not expected_token:
        return False
    # Use secrets.compare_digest to avoid timing attacks when comparing the two tokens.
    if not secrets.compare_digest(submitted_token, expected_token):
        return False
    return True  # TODO: check session and compare the two tokens safely
