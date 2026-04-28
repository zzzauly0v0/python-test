# ============================================================================
# 作业三：分类爬取 - 爬取不同分类的新闻
# ============================================================================
#
# 任务描述：
# 编写一个程序,爬取正北方网不同分类的新闻：
# 1. 定义多个分类的URL（如：内蒙古、国内、国际等）
# 2. 为每个分类创建一个爬取函数
# 3. 从每个分类页面提取新闻列表（标题、链接、时间等）
# 4. 将不同分类的新闻分别保存到不同的JSON文件
# 5. 统计每个分类爬取的新闻数量
#
# 要求：
# - 使用函数组织代码
# - 处理每个分类的网页结构差异
# - 添加适当的延时,避免请求过快
# - 使用异常处理确保某个分类失败不影响其他分类
# - 添加详细的注释
from bs4 import BeautifulSoup
import os 
import requests
import json
import re
import time
from urllib.parse import urlparse
CATEGORY_URLS = {
    "内蒙古": "https://www.northnews.cn/news/nmgnews/",
    "国内":   "https://www.northnews.cn/news/guonei/",
    "国际":   "https://www.northnews.cn/news/guoji/",
    "旅游":   "https://www.northnews.cn/tourist/",
    "经济":   "https://www.northnews.cn/finance/",
    "体育":   "https://www.northnews.cn/news/sports/",
    "文化":   "https://www.northnews.cn/cywh/tjyd/",
}

def extract_time_from_url(url: str) -> str | None:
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

def parse_news(soup: BeautifulSoup, category_url: str, category_name: str) -> list:
    """从BeautifulSoup对象中提取新闻标题、链接"""
    parsed = urlparse(category_url)
    base_url = f"{parsed.scheme}://{parsed.netloc}"  

    news_list = []  
    # 获取该soup的所有a标签数据
    for a_tag in soup.find_all('a', href=True):
        title = a_tag.get_text(strip=True)
        link = a_tag['href']

        if not title or len(title) < 5:
            continue

        if link.startswith('http'):
            full_link = link
        elif link.startswith('/'):
            full_link = base_url + link
        else:
            continue

        news_list.append({
            "title": title,
            "link": full_link,
            "category": category_name,
            "date": extract_time_from_url(full_link)
        })

    return news_list

def save_data(file: os.PathLike, data: list) -> bool:
    """ 将数据保存到json文件 """
    try:
        with open(file, "w", encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except PermissionError:
        print(f"权限不足:{file}")
    except Exception as e:
        print(f"保存文件失败:{e}")
    return False

def crawl_category(category_name: str, url: str, time_out: int) -> list:
    """ 爬取单个分类页面，返回该分类的新闻列表 """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    print(f"\n开始爬取分类: {category_name} -> {url}")

    try:
        response = requests.get(url, headers=headers, timeout=time_out)
        response.encoding = response.apparent_encoding
        print(f"  响应状态码: {response.status_code}")

        if response.status_code != 200:
            print(f"  请求失败，跳过此分类")
            return []

        soup = BeautifulSoup(response.text, 'html.parser')
        news_list = parse_news(soup, url, category_name)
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
    
def crawl_all_categories(time_out: int, output_dir: str = "output") -> dict:
    """
    遍历所有分类,分别爬取并保存到不同JSON文件
    返回每个分类的统计数量
    """
    # 创建输出文件夹
    os.makedirs(output_dir, exist_ok=True)

    # 统计每个分类的新闻数量
    stats = {}

    for i, (category_name, url) in enumerate(CATEGORY_URLS.items(), 1):
        # 添加延时，避免请求过快
        if i > 1:
            print("等待1秒后继续...")
            time.sleep(1)

        # 爬取该分类
        news_list = crawl_category(category_name, url, time_out)

        # 每个分类保存到单独的JSON文件
        file_path = os.path.join(output_dir, f"{category_name}.json")
        if save_data(file_path, news_list):
            print(f"  已保存到: {file_path}")

        # 记录统计
        stats[category_name] = len(news_list)

    return stats

def main():
    print("=" * 50)
    print("开始爬取正北方网各分类新闻")
    print("=" * 50)

    stats = crawl_all_categories(time_out=5, output_dir="output")

    print("\n" + "=" * 50)
    print("爬取完成！各分类统计：")
    print("=" * 50)
    total = 0
    for category, count in stats.items():
        print(f"  {category}: {count} 条")
        total += count
    print(f"\n  合计: {total} 条新闻")

if __name__ == "__main__":
    main()