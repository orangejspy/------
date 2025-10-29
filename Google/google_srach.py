import requests
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

# guggle_apikey配置
API_KEY = ""
# guggle搜索引擎ID
SEARCH_ENGINE_ID = ""
# 配置代理
proxies = {
    'http': '',
    'https': '',
}
# 关键词
query = "人工智能 filetype:pdf"
url = "https://www.googleapis.com/customsearch/v1"

# 存储已处理的链接，避免重复
seen_links = set()

# 用线程池执行并发请求
def fetch_page(page):
    start_index = page * 10 + 1  # 第1页从1开始，第2页从11开始...
    params = {
        'key': API_KEY,
        'cx': SEARCH_ENGINE_ID,
        'q': query,
        'num': 10,           # 每页最多返回 10 条
        'start': start_index, # 分页参数
        'lr': 'lang_zh',
        'gl': 'cn'
    }
    try:
        print(f"\n🔍 正在请求第 {page+1} 页 (start={start_index})...\n")
        response = requests.get(url, params=params, proxies=proxies, timeout=10)

        if response.status_code != 200:
            print(f"❌ HTTP 错误: {response.status_code}, 响应: {response.text}")
            return None

        data = response.json()

        if 'items' in data:
            results = []
            found_pdf = False
            for item in data['items']:
                link = item['link']
                title = item['title']

                # 只保留 PDF 链接
                if '.pdf' not in link.lower():
                    continue

                # 去重
                if link in seen_links:
                    continue
                seen_links.add(link)

                results.append((title, link))
                found_pdf = True

            if not found_pdf:
                print("⚠️ 本页未找到 PDF 文件")
            return results
        else:
            print("❌ 无结果或错误:", data.get('error', '未知错误'))
            return None
    except Exception as e:
        print(f"⚠️ 请求失败: {e}")
        return None

# 写入文件
def write_to_file(results):
    with open("google_search_results.txt", "w", encoding="utf-8") as file:
        for result in results:
            title, link = result
            file.write(f"📘 标题: {title}\n")
            file.write(f"🔗 链接: {link}\n")
            file.write("-" * 60 + "\n")  # 分隔线

# 主函数：执行线程池
#  futures = [executor.submit(fetch_page, page) for page in range(3)]  # 改变range的数字来改变请求的页数

def main():
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(fetch_page, page) for page in range(3)]  # 3页的请求
        all_results = []
        
        for future in as_completed(futures):
            results = future.result()
            if results:
                all_results.extend(results)
        
        # 写入文件
        if all_results:
            write_to_file(all_results)

if __name__ == "__main__":
    main()
