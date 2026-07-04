import re
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

book_list= [] #储存抓取到的书本信息
current_page = 1
class main_peak():
    def start_bookweb(self):
        service = Service(r"D:\anaconda3\msedgedriver.exe")
        self.driver = webdriver.Edge(service=service)
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver,10)
        time.sleep(1)
        self.driver.get("https://books.toscrape.com")
        btn = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//a[normalize-space()='Fiction']")))
        btn.click()
    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)

    def scroll_to_top(self):
        self.driver.execute_script("window.scrollTo(0,0);")


    def scrape_max_page(self):
        #提取页码最大数
        self.scroll_to_bottom()
        res=self.wait.until(EC.presence_of_element_located((By.XPATH,'//li[@class="current"]')))
        page_text = res.text
        max_page = max(re.findall(r"\d+",page_text))
        max_page_nums = int(max_page)
        self.scroll_to_top()
        time.sleep(1)

        return (max_page_nums)

    def turn_page_scrape(self):
        page_nums = self.scrape_max_page() #得到当前类型书籍的页数
        current_page = 1
        item =0
        try:
         for page_nums1 in range(1,page_nums+1):
            all_book_name = self.wait.until(EC.visibility_of_all_elements_located((By.CSS_SELECTOR,"article.product_pod h3 a")))
            item = all_book_name[0]
            book_name = item.get_attribute("title")#提取作品名称
            all_book_price = self.wait.until(EC.visibility_of_all_elements_located((By.CSS_SELECTOR,"p.price_color")))

            book = {"当前页数":current_page,
                    "书名":book_name,
                    "价格":all_book_price[0].text}
            book_list.append(book)

            if current_page == page_nums:
                break;
                # 点击下一页
            self.scroll_to_bottom()
            #滚动到元素避免遮挡
            #button = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//li[contains(@class,'next')]/a")))
            #button.click()

            button = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//a[contains(text(),'next')]")))
            button.click()
            current_page += 1

        finally:
            for book in book_list:
                print(book)
            self.driver.quit()





if __name__=="__main__":

    qd = main_peak()
    qd.start_bookweb()
    qd.turn_page_scrape()
