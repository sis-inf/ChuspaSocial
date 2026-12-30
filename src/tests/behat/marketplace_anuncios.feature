@local @local_chuspasocial @javascript
Feature: Book marketplace listings
  In order to buy and sell books between students
  As a student
  I need to publish listings, filter them by my courses and search them

  Background:
    Given the following "users" exist:
      | username | firstname | lastname | email                |
      | seller1  | Seller    | One      | seller1@example.com  |
      | student1 | Student   | One      | student1@example.com |
    And the following "courses" exist:
      | fullname | shortname |
      | Course 1 | C1        |
      | Course 2 | C2        |
    And the following "course enrolments" exist:
      | user     | course | role    |
      | seller1  | C1     | student |
      | seller1  | C2     | student |
      | student1 | C1     | student |
    And the following config values are set as admin:
      | config            | value | plugin             |
      | enablemarketplace | 1     | local_chuspasocial |

  Scenario: A student publishes a listing linked to a course and sees it in the courses tab
    Given I log in as "seller1"
    When I visit "/local/chuspasocial/listing_edit.php"
    And I set the following fields to these values:
      | title   | Calculus Volume 1 |
      | author  | James Stewart     |
      | price   | 15                |
      | Courses | Course 1          |
    And I press "Save changes"
    Then I should see "Changes saved"
    And I should see "Calculus Volume 1"
    And I should see "Book author: James Stewart"
    And I should see "Price: 15"
    And I should see "Courses: Course 1"
    And I visit "/local/chuspasocial/marketplace.php?tab=courses"
    And I should see "Calculus Volume 1"

  Scenario: The courses tab only shows listings linked to my enrolled courses
    Given I log in as "seller1"
    And I visit "/local/chuspasocial/listing_edit.php"
    And I set the following fields to these values:
      | title   | Book for Course 1 |
      | author  | Author One        |
      | price   | 10                |
      | Courses | Course 1          |
    And I press "Save changes"
    And I visit "/local/chuspasocial/listing_edit.php"
    And I set the following fields to these values:
      | title   | Book for Course 2 |
      | author  | Author Two        |
      | price   | 20                |
      | Courses | Course 2          |
    And I press "Save changes"
    And I log out
    When I log in as "student1"
    And I visit "/local/chuspasocial/marketplace.php?tab=courses"
    Then I should see "Book for Course 1"
    And I should not see "Book for Course 2"

  Scenario: A student searches listings by title and by author
    Given I log in as "seller1"
    And I visit "/local/chuspasocial/listing_edit.php"
    And I set the following fields to these values:
      | title   | Linear Algebra Done Right |
      | author  | Sheldon Axler             |
      | price   | 25                        |
      | Courses | Course 1                  |
    And I press "Save changes"
    And I log out
    When I log in as "student1"
    And I visit "/local/chuspasocial/marketplace.php?tab=search"
    And I set the field "Search books" to "Linear Algebra"
    And I press "Search"
    Then I should see "Linear Algebra Done Right"
    And I set the field "Search books" to "Axler"
    And I press "Search"
    And I should see "Linear Algebra Done Right"

  Scenario: A search without matches shows the empty message
    Given I log in as "student1"
    When I visit "/local/chuspasocial/marketplace.php?tab=search"
    And I set the field "Search books" to "Nonexistent Title 999"
    And I press "Search"
    Then I should see "No books available."

  Scenario: The marketplace is unavailable when an administrator disables it
    Given the following config values are set as admin:
      | config            | value | plugin             |
      | enablemarketplace | 0     | local_chuspasocial |
    And I log in as "student1"
    When I visit "/local/chuspasocial/marketplace.php"
    Then I should see "The marketplace is disabled."
    And I should not see "Publish book"
    And I visit "/local/chuspasocial/listing_edit.php"
    And I should see "The marketplace is disabled."
