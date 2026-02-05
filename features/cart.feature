@cart
Feature: Cart

  Scenario: Add a product and view it in cart
    Given user is logged in
    When user adds a product to cart
    And user opens the cart
    Then cart should contain at least 1 item

  Scenario: View empty cart
    Given user is logged in
    When user opens the cart
    Then cart should be empty

  Scenario: Remove product from cart
    Given user is logged in
    When user adds a product to cart
    And user opens the cart
    And user removes the product from cart
    Then cart should be empty

  Scenario: Continue shopping from cart
    Given user is logged in
    When user opens the cart
    And user clicks continue shopping
    Then user should be on products page
