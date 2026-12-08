@local @local_chuspasocial @javascript
Feature: Comments and reactions on a publication with AJAX
  In order to interact with publications without reloading the page
  As a student
  I need to be able to comment and react to a publication and keep those changes after reloading

  Background:
    Given the following "users" exist:
      | username | firstname | lastname | email                |
      | student1 | Student   | One      | student1@example.com |
    And I log in as "student1"
    And I visit "/local/chuspasocial/index.php"
    And I set the field "Post content" to "Publicacion para interactuar"
    And I press "Publish"
    And I should see "Publicacion para interactuar"

  Scenario: A student adds a comment to an existing publication
    Given I should see "No comments yet"
    When I set the field "Write a comment..." to "Comentario desde AJAX"
    And I press the "enter" key in the "Write a comment..." "field"
    Then I should see "Comentario desde AJAX"
    And I should not see "No comments yet"

  Scenario: A student adds and removes a reaction and the counter is updated
    Given I should see "0" in the "[data-region='reaction-count']" "css_element"
    When I click on "React to posts" "button"
    Then I should see "1" in the "[data-region='reaction-count']" "css_element"
    And I click on "React to posts" "button"
    And I should see "0" in the "[data-region='reaction-count']" "css_element"

  Scenario: The comment and the reaction are kept after reloading the page
    Given I set the field "Write a comment..." to "Comentario persistente"
    And I press the "enter" key in the "Write a comment..." "field"
    And I should see "Comentario persistente"
    And I click on "React to posts" "button"
    And I should see "1" in the "[data-region='reaction-count']" "css_element"
    When I reload the page
    Then I should see "Comentario persistente"
    And I should see "1" in the "[data-region='reaction-count']" "css_element"
