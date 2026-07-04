import allure
import pytest
from po_train import MainPeak,book_list

@pytest.fixture(scope="module")
def po_scrape_init():
    po_scrape = MainPeak()
    yield po_scrape
    try:
            po_scrape.driver.quit()
    except:
          pass

@allure.feature("登录书网站并点击Fiction功能")
def test_get_fiction_web(po_scrape_init):
  po_scrape_init.start_web()
  po_scrape_init.click_fiction()
  assert"books.toscrape.com" in po_scrape_init.driver.current_url
  assert"Fiction"in po_scrape_init.driver.page_source

@allure.feature("获取当前页面的最大页码")
def test_page_nums(po_scrape_init):
    maxp = po_scrape_init.get_max_page()
    assert maxp > 0

@allure.feature("测试翻页并提取第一本书的信息")
def test_scrape_book(po_scrape_init):
    allure.attach(
        body = po_scrape_init.driver.get_screenshot_as_png() ,
        name = " 翻页前照片",
        attachment_type= allure.attachment_type.PNG
    )
    po_scrape_init.turn_page()
    allure.attach(
        body=po_scrape_init.driver.get_screenshot_as_png(),
        name=" 翻页后照片",
        attachment_type=allure.attachment_type.PNG
    )
    assert len(book_list)>0
    #检查每条书籍信息是否完整
    first_book = book_list[0]
    assert "当前页数" in first_book
    assert "书名" in first_book
    assert "价格" in first_book