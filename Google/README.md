Google Custom Search API 爬虫

该项目使用 Python 编写，通过调用 Google Custom Search API 获取与“人工智能”相关的 PDF 文件，并将标题和链接保存到一个文本文件中。

## 依赖项
python版本： 3.9.9
运行本项目需要以下 Python 库：

- `requests`：用于向 Google Custom Search API 发送 HTTP 请求，2.32.4版本
- `concurrent.futures`：用于使用线程池（ThreadPoolExecutor）进行并发请求。
- `time`：用于在请求之间添加延迟，以避免过于频繁地请求。



你可以通过以下命令安装依赖项：
pip install requests

## 使用方法
1前往 Google Custom Search Engine 创建一个自定义搜索引擎。

2在 Google Cloud Console 中获取你的 API 密钥

3修改代码中的 API_KEY 和 SEARCH_ENGINE_ID 为你的实际值

本代码使用代理（如果需要的话），请根据实际情况配置代理设置。