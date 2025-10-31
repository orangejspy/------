 Google 
 一.该爬虫程序使用了以下库需要提前准备好
 1.beautifulsoup4 版本：4.13.4
 2.curl_cffi 版本：0.12.0
 3.python解释器 版本: 3.9.9
 4.time 内置模块
 5.random 内置模块
 6.csv 内置模块
 7.from concurrent.futures import ThreadPoolExecutor, as_completed 内置模块

二.需要梯子，代理
我这里使用的clash开的是tun模式（虚拟网卡）
传统模式你需要手动配置代理和端口
但是TUN 是一个虚拟网络设备，它在操作系统层面创建了一个虚拟网卡，有应用程序（包括 Python 脚本、curl、ping、游戏等）的流量都会自动经过 Clash

三.自己对google搜索接口反爬的思路
我发现请求频繁的话会弹出验证码，个人理解为谷歌的风控
谷歌对ip和指纹的要求都比较高
这边使用了curl_cffi，对指纹进行轮换并且发现"chrome110", "chrome116", "safari"能降低验证码的触发几率
并且还有反爬参数
sstk，ved我发现这两个参数都是动态，并且通过开发者工具进行调试，发现这两个参数并不好逆向，无法调试获取。

四.需要优质的ip
推荐两个ip代理平台：www.ipipgo.com  ipwo（都需要海外环境才可以使用）
使用ip的原因是因为谷歌对ip和指纹的要求都比较高，并且一个ip频繁请求容易触发验证码
如何使用ip代理的代码放在了iptun.py

因为我的机场有点问题所以代码里不会使用到ip