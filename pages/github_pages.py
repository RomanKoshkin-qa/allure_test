import allure
from selene import browser, by, have

class github_pages:
    @allure.step('Открываем главную страницу')
    def open_main_page(self):
        browser.open('https://github.com')

    @allure.step('Ищем репозиторий {repo}')
    def search_for_repository(self,repo):
        browser.element('.header-search-button').click()
        browser.element('#query-builder-test').type(repo).submit()

    @allure.step('Переходим по ссылке репозитория {repo}')
    def go_to_repository(self,repo):
        browser.element(by.link_text(repo)).click()

    @allure.step('Открываем tab Issue')
    def open_issues_tab(self):
        browser.element('#issues-tab').click()

    @allure.step('Проверяем наличие Issue с именем "Issue for test"')
    def should_be_text_issue_for_test(self,text):
        browser.element('[data-testid=issue-pr-title-link]').should(have.exact_text(text))