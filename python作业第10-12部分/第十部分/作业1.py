# ============================================================================
# 作业一：基础爬虫 - 获取网页内容
# ============================================================================
#
# 任务描述：
# 编写一个程序，爬取正北方网（https://www.northnews.cn/）的首页内容：
# 1. 使用requests库发送GET请求获取网页
# 2. 设置合适的请求头（User-Agent）
# 3. 打印响应状态码
# 4. 获取网页的标题（title标签）
# 5. 打印网页的部分内容（前500个字符）
# 6. 使用异常处理处理网络错误
#
# 要求：
# - 使用requests.get()发送请求
# - 设置合适的请求头
# - 使用try-except处理网络异常
# - 添加适当的注释
import requests
from bs4 import BeautifulSoup
import time

def safe_crawl(urls: list, time_out: int) -> list:
    results = []
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    for i, url in enumerate(urls, 1):
        # 从第二个请求开始等待0.5秒
        if i > 1:
            time.sleep(0.5)
            print("等待0.5秒后继续")

        print(f"\n请求 {i}/{len(urls)}: {url}")
        try:
            # 获取此次请求的响应信息
            response = requests.get(url, headers=headers, timeout=time_out)
            # 自动获取编码
            response.encoding = response.apparent_encoding
            print(f"检测到的编码: {response.encoding}")
            print(f"响应状态码: {response.status_code}")

            if response.status_code == 200:
                content = response.text
                soup = BeautifulSoup(content, 'html.parser')
                # 使用beautifulsoupo获取标题信息
                title = soup.title.string if soup.title else None
                print(f"网页的标题: {title}")
                print(f"网页的部分内容: {content[:500]}")

                result = {
                    "url": url,
                    "headers": dict(response.headers),
                    "status_code": response.status_code,
                    "title": title,
                    "content_preview": content[:500]
                }
                results.append(result)
            else:
                print(f"请求失败，状态码: {response.status_code}")
                results.append({"url": url, "status_code": response.status_code})

        except requests.exceptions.Timeout:
            print("请求超时，请检查网络连接")
            results.append({"url": url, "error": "timeout"})
        except requests.exceptions.ConnectionError:
            print("连接错误，无法连接到服务器") 
            results.append({"url": url, "error": "connection_error"})
        except requests.exceptions.HTTPError as e:
            print(f"HTTP错误: {e}")
            results.append({"url": url, "error": str(e)})
        except Exception as e:
            print(f"发生错误: {e}")
            results.append({"url": url, "error": str(e)})

    return results  


def main():
    urls = [
        "https://www.northnews.cn/",
        "https://www.northnews.cn/",
        "https://www.northnews.cn/"
    ]
    results = safe_crawl(urls, 5)
    print(f"\n共爬取 {len(results)} 个结果")


if __name__ == "__main__":
    main()