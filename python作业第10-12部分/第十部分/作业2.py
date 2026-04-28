# ============================================================================
# 作业二：解析网页 - 提取新闻标题和链接
# ============================================================================
#
# 任务描述：
# 编写一个程序,从正北方网首页提取新闻标题和链接：
# 1. 获取首页HTML内容
# 2. 使用BeautifulSoup解析HTML
# 3. 找到所有的新闻标题和对应的链接
# 4. 提取并显示前10条新闻的标题和链接
# 5. 将提取的数据保存到JSON文件
#
# 要求：
# - 使用BeautifulSoup解析HTML
# - 查找包含新闻标题的元素（可能需要观察网页结构）  
# - 提取链接时需要处理相对路径和绝对路径
# - 将数据保存为JSON格式
# - 添加适当的注释
import requests
from bs4 import BeautifulSoup
import json
import os
import time 

def load_data(file: os.PathLike) -> dict | None:   
    """ 从json文件加载数据出来 """
    try:
        if not os.path.exists(file):
            print(f"文件{file},不存在")
            return 
        with open(file, "r", encoding='utf-8') as f:
            data = json.load(f)
            return data
    except PermissionError:
        print(f" 权限不足:无法读取文件 '{file}'")
    except json.JSONDecodeError as e:
        print(f" JSON 格式无效 (通常在第 {e.lineno} 行):{e.msg}")
    except Exception as e:
        print(f" 加载文件发生未知错误:{e}")

def save_data(file: os.PathLike, data: list) -> bool:
    """ 将数据添加到json文件中去"""
    try:
        with open(file, "w", encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except PermissionError:
        print(f"权限不足:{file}")
    except Exception as e:
        print(f" 保存文件失败:{e}")
    return False

def parse_news(soup: BeautifulSoup, base_url: str) -> list:
    news_list = []
    for a_tag in soup.find_all('a', href=True):
        title = a_tag.get_text(strip=True)  # 获取文字并去除空白
        link = a_tag['href']

        # 过滤掉空标题、过短的文字（导航栏按钮等）
        if not title or len(title) < 5:
            continue

        # 相对路径 → 转换为绝对路径
        if link.startswith('http'):
            # 已经是绝对路径,直接使用
            full_link = link
        elif link.startswith('/'):
            # 相对根路径,拼上域名
            full_link = base_url + link
        else:
            # 其他相对路径,跳过
            continue

        news_list.append({
            "title": title,
            "link": full_link
        })

    return news_list


def safe_crawl(urls: list, time_out: int, w_file: os.PathLike, r_file) -> None:
    load_data(r_file)
    results = []
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    for i, url in enumerate(urls, 1):
        if i > 1:
            time.sleep(0.5)
            print("等待0.5秒后继续")

        print(f"\n请求 {i}/{len(urls)}: {url}")
        try:
            response = requests.get(url, headers=headers, timeout=time_out)
            response.encoding = response.apparent_encoding
            print(f"检测到的编码: {response.encoding}")
            print(f"响应状态码: {response.status_code}")

            if response.status_code == 200:
                content = response.text
                soup = BeautifulSoup(content, 'html.parser')
                title = soup.title.string if soup.title else None
                print(f"网页的标题: {title}")

                # 提取新闻列表
                base_url = "https://www.northnews.cn"
                all_news = parse_news(soup, base_url)

                # 只取前10条
                top10_news = all_news[:10]

                print(f"\n找到新闻总数: {len(all_news)} 条,展示前10条:")
                for idx, news in enumerate(top10_news, 1):
                    print(f"  {idx}. {news['title']}")
                    print(f"     {news['link']}")

                result = {
                    "url": url,
                    "status_code": response.status_code,
                    "page_title": title,
                    "news_count": len(all_news),         
                    "top10_news": top10_news             
                }
                results.append(result)
            else:
                print(f"请求失败,状态码: {response.status_code}")
                results.append({"url": url, "status_code": response.status_code})

        except requests.exceptions.Timeout:
            print("请求超时,请检查网络连接")
            results.append({"url": url, "error": "timeout"})
        except requests.exceptions.ConnectionError:
            print("连接错误,无法连接到服务器") 
            results.append({"url": url, "error": "connection_error"})
        except requests.exceptions.HTTPError as e:
            print(f"HTTP错误: {e}")
            results.append({"url": url, "error": str(e)})
        except Exception as e:
            print(f"发生错误: {e}")
            results.append({"url": url, "error": str(e)})

    save_data(w_file, results)
def main():
    w_file = "write.json"
    r_file = "read.json"
    urls = [
        "https://www.northnews.cn/",
        "https://www.northnews.cn/",
        "https://www.northnews.cn/"
    ]

    safe_crawl(urls, 5, w_file, r_file)

if __name__ == "__main__":
    main()