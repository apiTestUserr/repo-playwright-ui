@auth
Feature: Authentication

  Scenario: Login with valid credentials
    Given user is on the login page
    When user logs in with valid credentials
    Then user should be redirected to products page

  Scenario: Login with invalid credentials
    Given user is on the login page
    When user logs in with invalid credentials
    Then login button should still be displayed
    And error message should be displayed

  Scenario: Login with empty username
    Given user is on the login page
    When user logs in with empty username
    Then login button should still be displayed
    And error message should be displayed

  Scenario: Login with empty password
    Given user is on the login page
    When user logs in with empty password
    Then login button should still be displayed
    And error message should be displayed

  Scenario: Login with locked out user
    Given user is on the login page
    When user logs in with locked out user
    Then login button should still be displayed
    And error message should be displayed
