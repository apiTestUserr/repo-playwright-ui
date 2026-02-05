@inventory
Feature: Inventory

  Scenario: Inventory page shows products
    Given user is logged in
    Then inventory should show products

  Scenario: Add one product to cart from inventory
    Given user is logged in
    When user adds a product to cart
    Then cart badge should be 1

  Scenario: Sort products by name A to Z
    Given user is logged in
    When user sorts products by name A to Z
    Then inventory should show products

  Scenario: Sort products by price low to high
    Given user is logged in
    When user sorts products by price low to high
    Then inventory should show products
