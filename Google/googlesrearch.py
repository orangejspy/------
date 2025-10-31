from curl_cffi import requests
from bs4 import BeautifulSoup
import time
import random
import csv
import warnings
from concurrent.futures import ThreadPoolExecutor, as_completed

warnings.filterwarnings('ignore')


# ==================== 请求头，cookie等参数设置（使用接口的bash） ====================
headers = {

}
cookies = {
    
}
url = ""
params_base = {
   
}

# ==================== 指纹设置（轮换以下三个指纹,Google对指纹有检测） ====================
VERSIONS = [
    "chrome110", "chrome116", "safari"  # 这三个是我测试后，发现比较好用的
]

# ==================== 采集函数（TUN 模式直连） ====================
def fetch_page(start):
    params = params_base.copy()
    params["start"] = str(start)

    # 随机但安全的指纹轮换
    impersonate = random.choice(VERSIONS)
    page_num = (start // 10) + 1
    print(f"正在请求第 {page_num} 页... (使用指纹: {impersonate})")

    try:
        response = requests.get(
            url, params=params, headers=headers, cookies=cookies,
            timeout=30, verify=False, impersonate=impersonate
        )

        if response.status_code != 200:
            print(f"【异常】第 {page_num} 页 - 状态码: {response.status_code}")
            return []

        # 增强诊断：检查挑战/空页
        text_lower = response.text.lower()
        if any(kw in text_lower for kw in ["captcha", "unusual traffic", "challenge", "verify"]):
            print(f"【反爬警报】第 {page_num} 页触发挑战页！建议暂停脚本，手动浏览器验证。响应片段: {response.text[:200]}...")
            return []
        if "no results" in text_lower or "没有找到" in response.text:
            print(f"【警告】第 {page_num} 页无结果（可能搜索上限）。")
            return []
        # 用 BeautifulSoup 解析 HTML，构建 DOM 树，方便 CSS 选择器提取。
        soup = BeautifulSoup(response.text, 'html.parser')
        results = soup.find_all('div', class_='MjjYud')
        if not results:
            print(f"【解析失败】第 {page_num} 页无结果容器！可能指纹异常。响应片段: {response.text[:200]}...")
            return []
        # 初始化一个列表，用于存储采集到的 PDF 链接。
        pdf_links = []
        # 遍历每个搜索结果项，逐个提取信息。
        for div in results:
            # 找到结果标题链接
            a = div.find('a', href=True)
            # 找到 标题文本 
            span = div.find('span', class_='VuuXrf')
            if a and span:
                href = a['href']
                title = span.get_text(strip=True)
                if href.lower().endswith('.pdf'):
                    pdf_links.append({'name': title, 'url': href})
                    print(f"采集: {title}")

        if not pdf_links:
            print(f"【空页诊断】第 {page_num} 页成功但0 PDF - 检查是否挑战页变体。总结果div: {len(results)}")

        print(f"第 {page_num} 页 采集 {len(pdf_links)} 个 PDF\n")
        return pdf_links

    except Exception as e:
        print(f"【异常】第 {page_num} 页: {type(e).__name__}: {e}")
        return []

# ==================== 主程序 ====================
def main():
    all_pdfs = []
    max_pages = 10
    max_workers = 1  # 暂降到1，成功后再调2（线程数）

    print("开始安全采集（低风险指纹轮换）...\n")
    print(f"线程数: {max_workers}, 总页数: {max_pages}, 指纹: {', '.join(VERSIONS)}")
    print("=" * 70)

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(fetch_page, start) for start in range(0, max_pages * 10, 10)]
        for future in as_completed(futures):
            try:
                links = future.result()
                all_pdfs.extend(links)
            except Exception as exc:
                print(f"【线程异常】: {exc}")

            time.sleep(random.uniform(5, 8))  # 稍增延时，防触发

    print("请求完成，开始去重...")
    seen = set()
    unique_pdfs = [pdf for pdf in all_pdfs if pdf['url'] not in seen and not seen.add(pdf['url'])]

    print(f"去重完成: {len(unique_pdfs)} 个唯一 PDF")
    try:
        with open('google_search_results.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['标题', '链接'])
            writer.writerows([[pdf['name'], pdf['url']] for pdf in unique_pdfs])
        print("CSV 保存成功")
    except Exception as e:
        print(f"CSV 失败: {e}")

    print("=" * 70)
    print(f"总计: {len(unique_pdfs)} PDF -> google_search_results.csv")
    print("结束")

if __name__ == "__main__":
    main()