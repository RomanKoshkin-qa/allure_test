import allure
from selene import browser, by, have
from pages.github_pages import github_pages
from allure_commons.types import Severity



def test_issue_name_selene_only():
    browser.open('https://github.com')

    browser.element('.header-search-button').click()
    browser.element('#query-builder-test').type('RomanKoshkin-qa/allure_test').submit()
    browser.element(by.link_text('RomanKoshkin-qa/allure_test')).click()
    browser.element('#issues-tab').click()

    browser.element('[data-testid=issue-pr-title-link]').should(have.exact_text('Issue for test'))


def test_issue_steps():
    with allure.step('Открываем главную страницу'):
        browser.open('https://github.com')

    with allure.step('Ищем репозиторий'):
        browser.element('.header-search-button').click()
        browser.element('#query-builder-test').type('RomanKoshkin-qa/allure_test').submit()

    with allure.step('Переходим по ссылке репозитория'):
        browser.element(by.link_text('RomanKoshkin-qa/allure_test')).click()

    with allure.step('Открываем tab Issue'):
        browser.element('#issues-tab').click()

    with allure.step('Проверяем наличие Issue с именем "Issue for test"'):
        browser.element('[data-testid=issue-pr-title-link]').should(have.exact_text('Issue for test'))


def test_decorator_test():
    allure.dynamic.tag("web")
    allure.story('Соответствие названия созданного Issue')
    github = github_pages()
    github.open_main_page()
    github.search_for_repository('RomanKoshkin-qa/allure_test')
    github.go_to_repository('RomanKoshkin-qa/allure_test')
    github.open_issues_tab()
    github.should_be_text_issue_for_test('Issue for test')

@allure.tag("web")
@allure.severity(Severity.CRITICAL)
@allure.label('owner', 'RomanKoshkin')
@allure.feature('Issues')
@allure.story('Соответствие названия созданного Issue')
@allure.link('https://github.com', name='Testing')
def test_allure_labels():
    pass

