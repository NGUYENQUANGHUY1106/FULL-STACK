from .settings import *

# Keep the local development database separate from the original XAMPP database.
DATABASES = {
    "default": {
        **DATABASES["default"],
        "NAME": "DoAn_local",
        "OPTIONS": {"init_command": "SET sql_mode='STRICT_TRANS_TABLES'"},
    }
}
