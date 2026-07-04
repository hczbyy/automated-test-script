from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support  import expected_conditions as EC
from selenium.webdriver.edge.service import Service
import re
book_list=[]

class MainPeak:
   #首页fiction按钮
   fiction = (By.XPATH,"//a[normalize-space()='Fiction']")
   #页面底部页码信息元素
   page_ele = (By.XPATH,'//li[@class="current"]')
   #单页所有书书名的条目
   all_book_name = (By.CSS_SELECTOR,"article.product_pod h3 a")
   #单页所有书价格的条目
   all_book_price = (By.CSS_SELECTOR,"p.price_color")
   #next按钮
   next_page_btn = (By.XPATH,"//a[contains(text(),'next')]")

   #通用步骤
   #启动edge浏览器并且设置显示等待等待
   def init_driver(self):
      service = Service(r"D:\anaconda3\msedgedriver.exe")#此路径为驱动路径
      self.driver = webdriver.Edge(service=service)
      self.driver.maximize_window()
      self.wait = WebDriverWait(self.driver,5)

   #locator为输入定位元素
   def get_element(self,locator):
      return self.wait.until(EC.visibility_of_element_located(locator))

   def click_element(self,locator):
      ele1 = self.get_element(locator)
      ele1.click()

   def scroll_to_bottom(self):#滑到页面底
      self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

   def scroll_to_top(self):  #滑倒页面顶
      self.driver.execute_script("window.scrollTo(0,0);")

   #test功能
   #打开浏览器并跳转至目标页面
   def start_web(self):
      self.init_driver()
      self.driver.get("https://books.toscrape.com")

   #点击fiction功能
   def click_fiction(self):
      self.click_element(self.fiction)

   def get_max_page(self):
      self.scroll_to_bottom()
      page_text =self.get_element(self.page_ele).text
      max_page = max(re.findall(r"\d+", page_text)) #提取text里的数字
      return int(max_page)

   def turn_page(self):
      page_nums = self.get_max_page()
      current_page = 0
      for page in range(1,page_nums+1):
         all_book_name = self.get_element(self.all_book_name)
         book_name = all_book_name.get_attribute("title")  # 提取作品名称
         book_price = self.get_element(self.all_book_price)
         book = {"当前页数": current_page,
              "书名": book_name,
              "价格": book_price.text}
         book_list.append(book)
         current_page += 1
         if current_page != page_nums:
           self.scroll_to_bottom
           self.click_element(self.next_page_btn)




if __name__=="__main__":
   app = MainPeak()
   app.start_web()
   app.click_fiction()
   app.turn_page()
   for book in book_list:
      print(book)
   app.driver.quit()
