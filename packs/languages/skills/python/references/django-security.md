# Django and DRF security (check current docs; 2026-12)

## Authorisation
- `has_object_permission` runs only through `get_object()` (or an explicit `check_object_permissions`). It never filters lists and does not apply to create.
- Scope `get_queryset()` by the requesting user or tenant; custom `@action`s and function views that use `.objects` or `self.queryset` bypass that scope.
- Set `DEFAULT_PERMISSION_CLASSES` to `IsAuthenticated` and open endpoints one by one; DRF's own default allows anyone.
- A model-permission mixin does not mean "owner only": state both rules and test another user's object.
- The first authentication class decides whether an anonymous request gets 401 or 403 (session auth gives 403).

## Input and output
- `raw()`, `cursor.execute()` and `RawSQL` take parameters, never f-strings. Column names and ordering from a request need an allow-list.
- `mark_safe` and `|safe` on user data is XSS; build HTML with `format_html`, which escapes its arguments. For JSON in a page use `json_script`, not `escapejs` inside an unquoted expression.
- Redirect targets from a request: `url_has_allowed_host_and_scheme`.
- Uploads: limit size, check content as well as extension, generate the stored name, serve from where nothing executes, ideally another origin. Magic-byte sniffing does not make a file safe.

## Settings
- `DEBUG=False`, explicit `ALLOWED_HOSTS`, `SECRET_KEY` from the environment with no fallback default; rotate with `SECRET_KEY_FALLBACKS`.
- `SECURE_SSL_REDIRECT`, secure session and CSRF cookies. Behind a proxy set `SECURE_PROXY_SSL_HEADER` only if the proxy strips the client's copy.
- HSTS: start with a small `SECURE_HSTS_SECONDS`; include-subdomains and preload are hard to undo.
- `SECURE_BROWSER_XSS_FILTER` no longer exists (removed in 4.0).
- CSP: built in from 6.0 (`SECURE_CSP`, `django.middleware.csp.ContentSecurityPolicyMiddleware`, try `SECURE_CSP_REPORT_ONLY` first); older versions need `django-csp`.
- `CSRF_COOKIE_HTTPONLY=True` stops JavaScript reading the cookie, so AJAX must take the token from `{% csrf_token %}` in the page. It adds little protection.
- `csrf_exempt` only for endpoints authenticated another way, such as a webhook that verifies a signature over the raw body.

## Abuse
DRF throttling is not a brute-force or denial-of-service defence (its counters are not atomic): enforce limits at the gateway too.
