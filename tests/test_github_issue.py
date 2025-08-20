import allure
from allure_commons.types import Severity
from selene import browser, by, have

def test_issue_name_selene_only():
    browser.open('https://github.com')

    browser.element('.header-search-button').click()
    browser.element('#query-builder-test').type('RomanKoshkin-qa/allure_test').submit()
    browser.element(by.link_text('RomanKoshkin-qa/allure_test')).click()
    browser.element('#issues-tab').click()

    browser.element('[data-testid=issue-pr-title-link]').should(have.exact_text('Issue for test'))
