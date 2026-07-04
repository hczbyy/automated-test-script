from train_scrape import main_peak,book_list
import pytest
import allure

@pytest.fixture(scope="module")
def spider_init():
        spider = main_peak()
        yield spider
        try:
            spider.driver.quit()
        except:
            pass

@allure.feature("书籍爬虫功能")
@allure.story("网站页面访问测试")
def test_spider_lauch_page(spider_init):
    spider_init.start_bookweb()
    assert"books.toscrape.com" in spider_init.driver.current_url
    assert "Fiction" in spider_init.driver.page_source

@allure.feature("书籍爬虫功能")
@allure.story("页码解析功能")
def test_max_page(spider_init):
    max_p = spider_init.scrape_max_page()
    assert max_p > 0


@allure.feature("书籍爬虫功能")
@allure.story("完整翻页抓取流程")
def test_full_scrape_process(spider_init):
    """完整流程测试：翻页抓取书籍数据"""
    spider_init.turn_page_scrape()
    # 校验成功抓取到数据
    assert len(book_list) > 0
    # 校验每条数据字段完整
    first_book = book_list[0]
    assert "当前页数" in first_book
    assert "书名" in first_book
    assert "价格" in first_book
