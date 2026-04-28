# ============================================================================
# 作业四：综合应用 - 完整的新闻爬虫系统
# ============================================================================
#
# 任务描述：
# 编写一个完整的新闻爬虫系统，参考教学代码的NewsCrawler类：
# 1. 定义一个NorthNewsCrawler类
#    - __init__方法：初始化，设置基础URL和请求头
#    - get_category_urls方法：返回各个分类的URL字典
#    - get_news_list方法：从分类页面获取新闻列表
#    - get_news_content方法：获取单篇新闻的详细内容
#    - crawl_category方法：爬取某个分类的所有新闻
#    - crawl_all_categories方法：爬取所有分类的新闻
#    - save_data方法：将数据保存到JSON文件
# 2. 在主程序中：
#    - 创建爬虫实例
#    - 爬取指定分类或所有分类的新闻
#    - 保存数据
#    - 显示爬取统计信息
#
# 要求：
# - 使用类组织代码结构
# - 使用Session复用连接，提高效率
# - 添加适当的延时和异常处理
# - 清理提取的文本内容（去除空白、换行等）
# - 支持保存到JSON文件
# - 添加详细的注释和错误处理
from bs4 import BeautifulSoup
import os 
import requests
import json
import re
import time
from urllib.parse import urlparse

class NorthNewsCrawler:
    def __init__(self, urls: dict, header:dict):
        """初始化,设置基础URL和请求头"""
        self.urls = urls
        self.header = header

    def get_category_urls(self):
        """返回各个分类的URL字典"""
        return self.urls

    def extract_time_from_url(self, url: str) -> str | None:
        """ 从URL中提取日期 """
        # 正则匹配 \d{4}匹配4个数字,捕获两组
        match = re.search(r'/(\d{4})/(\d{4})/', url)
        if match:
            year = match.group(1)           
            monthday = match.group(2)       
            month = monthday[:2]            
            day = monthday[2:]              
            return f"{year}-{month}-{day}"  
        return None  

    def get_news_content(self, url: str) -> str:
        """获取单篇新闻的详细内容"""
        try:
            response = requests.get(url, headers=self.header, timeout=10)
            response.encoding = 'utf-8'
            soup = BeautifulSoup(response.text, 'html.parser')
            
            content_selectors = [
                {'class': 'article-content'},
                {'class': 'news-content'},
                {'class': 'content'},
                {'id': 'content'},
                {'class': 'article'},
            ]
            
            content_div = None
            for selector in content_selectors:
                content_div = soup.find('div', selector)
                if content_div:
                    break
            
            if not content_div:
                return ""
            
            # 提取所有段落文字
            paragraphs = content_div.find_all('p')
            content = "\n".join(p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True))
            return content

        except requests.RequestException as e:
            print(f"请求失败: {url}, 错误: {e}")
            return ""
        
    def get_news_list(self, soup: BeautifulSoup, category_url: str, category_name: str) -> list :
        """从分类页面获取新闻列表"""
        parsed = urlparse(category_url)
        base_url = f"{parsed.scheme}://{parsed.netloc}"  

        news_list = []
        for a_tag in soup.find_all('a', href=True):
            title = a_tag.get_text(strip=True) # 获取标题
            link = a_tag['href']

            if not title or len(title) < 5:
                continue
            
            # 返回新闻链接的http地址
            if link.startswith('http'):
                full_link = link
            elif link.startswith('/'):
                full_link = base_url + link
            else:
                continue

            # 将获取到的新闻
            news_list.append({
                "title": title,
                "link": full_link,
                "category": category_name,
                "date": self.extract_time_from_url(full_link),
                "content":self.get_news_content(full_link)
            })

        return news_list

    def crawl_category(self, category_name: str, url: str, time_out: int):
        """爬取某个分类的所有新闻"""
        print(f"\n开始爬取分类: {category_name} -> {url}")

        try:
            response = requests.get(url, headers=self.header, timeout=time_out)
            response.encoding = response.apparent_encoding
            print(f"  响应状态码: {response.status_code}")

            if response.status_code != 200:
                print(f"  请求失败，跳过此分类")
                return []

            soup = BeautifulSoup(response.text, 'html.parser')
            news_list = self.get_news_list(soup, url, category_name)
            print(f"  共提取到 {len(news_list)} 条新闻")
            return news_list

        except requests.exceptions.Timeout:
            print(f"  {category_name}请求超时，跳过")
            return []
        except requests.exceptions.ConnectionError:
            print(f"  {category_name}连接失败，跳过")
            return []
        except Exception as e:
            print(f"  {category_name}发生错误: {e}，跳过")
            return []


    def crawl_all_category(self, time_out: int, output_dir: str = "output_cls") -> dict:
        """爬取所有分类的新闻"""
        os.makedirs(output_dir, exist_ok=True)

        # 统计每个分类的新闻数量
        stats = {}

        for i, (category_name, url) in enumerate(self.urls.items(), 1):
            # 添加延时，避免请求过快
            if i > 1:
                print("等待1秒后继续...")
                time.sleep(1)

            # 爬取该分类
            news_list = self.crawl_category(category_name, url, time_out)

            # 每个分类保存到单独的JSON文件
            file_path = os.path.join(output_dir, f"{category_name}.json")
            if self.save_data(file_path, news_list):
                print(f"  已保存到: {file_path}")

            # 记录统计
            stats[category_name] = len(news_list)

        return stats

    def save_data(self, file: os.PathLike, data: list) -> bool:
        """将数据保存到JSON文件"""
        try:
            with open(file, "w", encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except PermissionError:
            print(f"权限不足:{file}")
        except Exception as e:
            print(f"保存文件失败:{e}")
        return False

def main():
    CATEGORY_URLS = {
        "内蒙古": "https://www.northnews.cn/news/nmgnews/",
        "国内":   "https://www.northnews.cn/news/guonei/",
        "国际":   "https://www.northnews.cn/news/guoji/",
        "旅游":   "https://www.northnews.cn/tourist/",
        "经济":   "https://www.northnews.cn/finance/",
        "体育":   "https://www.northnews.cn/news/sports/",
        "文化":   "https://www.northnews.cn/cywh/tjyd/",
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    crawler = NorthNewsCrawler(CATEGORY_URLS, headers)

    stats = crawler.crawl_all_category(time_out=10)

    print("\n========== 爬取统计 ==========")
    for category, count in stats.items():
        print(f"  {category}: {count} 条新闻")
    print(f"  总计: {sum(stats.values())} 条")


if __name__ == "__main__":
    main()