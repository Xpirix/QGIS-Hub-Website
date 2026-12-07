import ast
import os

import ldap
from django_auth_ldap.config import GroupOfNamesType, LDAPSearch

ldap.set_option(ldap.OPT_X_TLS_REQUIRE_CERT, ldap.OPT_X_TLS_NEVER)

# Keep ModelBackend around for per-user permissions and maybe a local superuser.
AUTHENTICATION_BACKENDS = (
    "django.contrib.auth.backends.ModelBackend",
    "django.contrib.auth.backends.RemoteUserBackend",
    "allauth.account.auth_backends.AuthenticationBackend",
)

if ast.literal_eval(os.environ.get("ENABLE_LDAP", "False")):
    # Last, so local and social accounts sign in without waiting for the directory.
    AUTHENTICATION_BACKENDS += ("django_auth_ldap.backend.LDAPBackend",)
    # Baseline configuration.
    AUTH_LDAP_SERVER_URI = "ldaps://ldap.osgeo.org"


AUTH_LDAP_USER_DN_TEMPLATE = "uid=%(user)s,ou=People,dc=osgeo,dc=org"

# Populate the Django user from the LDAP directory.
AUTH_LDAP_USER_ATTR_MAP = {
    "first_name": "givenName",
    "last_name": "sn",
    "email": "mail",
}
# Cache group memberships for an hour to minimize LDAP traffic
AUTH_LDAP_CACHE_TIMEOUT = 3600
# Give up quickly when the directory cannot be reached, so the local backends run.
AUTH_LDAP_CONNECTION_OPTIONS = {
    ldap.OPT_NETWORK_TIMEOUT: 5,
    ldap.OPT_TIMEOUT: 10,
}
