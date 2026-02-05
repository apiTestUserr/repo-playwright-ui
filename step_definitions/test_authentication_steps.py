from __future__ import annotations

# Import step modules so pytest-bdd can discover step definitions
import step_definitions.common_steps  # noqa: F401
import step_definitions.auth_steps  # noqa: F401

from pytest_bdd import scenarios

scenarios("../features/authentication.feature")
