```gherkin
Feature: Movie ticket booking

  Scenario: A customer books two tickets
    Given a movie has 20 available seats
    And the customer is 25 years old
    When the customer requests 2 tickets
    Then the booking succeeds for 2 tickets
    And 18 seats remain available

  Scenario: A customer aged 13 books the last two seats
    Given a movie has 2 available seats
    And the customer is 13 years old
    When the customer requests 2 tickets
    Then the booking succeeds for 2 tickets
    And the movie has no seats left

  Scenario: A customer under 13 tries to book a ticket
    Given a movie has 20 available seats
    And the customer is 12 years old
    When the customer requests 1 ticket
    Then the booking fails because the customer is under 13
    And 20 seats remain available

  Scenario: A customer requests zero tickets
    Given a movie has 20 available seats
    And the customer is 25 years old
    When the customer requests 0 tickets
    Then the booking fails because the ticket quantity must be greater than zero
    And 20 seats remain available

  Scenario: A customer requests more tickets than there are seats
    Given a movie has 2 available seats
    And the customer is 25 years old
    When the customer requests 3 tickets
    Then the booking fails because there are not enough seats
    And 2 seats remain available

  Scenario: A customer tries to book a sold-out movie
    Given a movie has no available seats
    And the customer is 25 years old
    When the customer requests 1 ticket
    Then the booking fails because the movie is sold out
    And the movie still has no available seats
```
