# Fixes applied

- Added an initial database migration for the Task model.
- Tightened registration validation and duplicate-email handling.
- Enforced task ownership in both queryset scoping and object permissions.
- Added tests for registration, duplicate emails, anonymous access, CRUD, and cross-user isolation.
- Added a JSON API root endpoint.
- Improved environment configuration, JWT lifetimes, static root, and production SECRET_KEY guard.
- Updated setup instructions for Windows, macOS, and Linux.

## Verification performed in this workspace

- All Python source files passed `py_compile` syntax compilation.
- Both Postman JSON files parsed successfully.
- Django runtime checks and the test suite could not be executed here because Django and the project dependencies were not preinstalled and package installation was blocked by unavailable network access. Run `python manage.py check`, `python manage.py migrate`, and `python manage.py test` locally after installing `requirements.txt`.
