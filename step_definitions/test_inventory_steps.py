from __future__ import annotations

import step_definitions.common_steps  # noqa: F401
import step_definitions.inventory_steps  # noqa: F401
import step_definitions.cart_steps  # noqa: F401  (cart badge step)

from pytest_bdd import scenarios

scenarios("../features/inventory.feature")
