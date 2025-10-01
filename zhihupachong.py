from multiprocessing.connection import answer_challenge

import requests
import pandas as pd

url = 'https://www.zhihu.com/api/v3/feed/topstory/hot-lists/total?limit=50&desktop=true'
headers = {
    'Accept':'*/*',
    'Accept-Encoding':'gzip, deflate, br,zstd',
    'Accept-Language':'zh-CN,zh;q=0.9',
    'Cookie':'_zap=f22af2da-3ecd-4dd4-a27c-e1b1ab1d61bf; d_c0=JPJToK5mWxqPTl7LQFKYAyH_LV_K4TIxb3w=|1745590422; __snaker__id=TlVrIZkhAzfuW9Av; q_c1=2eb0019b3d8b454d9f9f8b9a9edc7eb6|1745590448000|1745590448000; _xsrf=afqZMi2Gu3jrzh5hM1yAVJdegBhXeAeJ; edu_user_uuid=edu-v1|d00216d1-463b-4eb7-bc3f-8e449e785423; __zse_ck=004_V0nlP7oeQgTcJ40ZdZXqRjyv5nXJPhyLBXW/QI8g7P3=S2tcUNZx62C3hcIVDXymoi9mNH=4hiez0gKR9inVAjCohwH/DX3s=4UGbj7KedpltFytfwkzmla7Dbo2iV3w-RUW4wTQ2PhKh9poO6l3OpLtKqbELxy5c5ulwlSyei2W/SL7GXZApN8rGvOutN4BOT5JGTO9vPYz+MscIBLa82Qs8UmUYYNGABzrhHtiBEQmlkUTUd8fKXNZpnrG8k/2w; tst=r; z_c0=2|1:0|10:1758679849|4:z_c0|92:Mi4xQ3dkbUdRQUFBQUFrOGxPZ3JtWmJHaVlBQUFCZ0FsVk5LYUhBYVFBcXZ0bnJLZWp6bVhzYng1dzV2VXlHSDR1Rl9R|490979a31024850c45ed2738113405af8f8d6ce74afe5a1b71310a98842212c6; HMACCOUNT=4C8EB67F46458F9D; SESSIONID=8RsaDTqxVGk5grY34Nom5UQw1vIybnZuXhi1hLh3JKN; JOID=VloRBkkUVdJc5A2GF4Szwfwle8UNKgGgOqZf8W5EFL9ohHnZIn27CDXkDYERRkekV73KX3REzXwc05152FdZn7s=; osd=UlwXC0IQU9RR7wmAEYm4xfojds4JLAetMaJZ92NPELluiXLdJHu2AzHiC4waQkGiWrbOWXJJxnga1ZBy3FFfkrA=; Hm_lvt_98beee57fd2ef70ccdd5ca52b9740c49=1758679851; Hm_lpvt_98beee57fd2ef70ccdd5ca52b9740c49=1759308135; BEC=4589376d83fd47c9203681b16177ae43',
    'Priority':'u=1, i',
    'Referer':'https://www.zhihu.com/hot',
    'Sec-ch-ua': '"Not A(Brand";v="8", "Chromium";v="132", "Google Chrome";v="132"',
    'Sec-ch-ua-mobile':'?0',
    'Sec-ch-ua-Platform':'"Windows"',
    'Sec-fetch-dest':'empty',
    'Sec-fetch-mode':'cors',
    'Sec-fetch-site':'same-origin',
    'User-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36',
    'X-api-version':'3.0.76',
    'X-requested-with':'fetch',
    'X-zse-93':'101_3_3.0',
    'X-zse-96':'2.0_9xaHBS5XM+ZHlWoXF8HPKsO5sAi797vFBhgsggLLGwlutfvvp/XNm5gDFqULadf3',
    'X-zst-81':'3_2.0aR_sn77yn6O92wOB8hPZnQr0EMYxc4f18wNBUgpTQ6nxERFZ80Y0-4Lm-h3_tufIwJS8gcxTgJS_AuPZNcXCTwxI78YxEM20s4PGDwN8gGcYAupMWufIeQuK7AFpS6O1vukyQ_R0rRnsyukMGvxBEqeCiRnxEL2ZZrxmDucmqhPXnXFMTAoTF6RhRuLPF6ef7qt10hL0DUNMcDgmTgVfSJrG9CcpJvNYK0YOkcLqWGXs6wpCEwSMfhrTvXXOWBN9AqYKPuV0UGx96DHfkGcYnUcCDGL_9wSGK0L1TuC_kL38I9xYkgOGABO9_bXxbigfZcXGgJxYI9YOHDSm0UpqJqV9ucOVoTgLYLCLhDr_8G39CqfzWhOmFhg9kH3VQwtOGbxKtrxfOJXfnCw1YJNLUgLftB3MjwLytUcf1BNm39pK0BXLPGLyCuV8qcOK9gHYK0NB3gHBo9Y8-CHY8MoqUbXG8Cc8wwLC-rNC',
}
r = requests.get(url, headers=headers)
print(r.status_code)
json_data = r.json()
#定义空列表
order_list = []#排名
title_list = []#标题
desc_list = []#描述
url_list = []#热榜链接
hot_value_list = []#热度值
answer_count_list = []#回答数
data_list = json_data['data']#json树状结构父节点
order = 1 #热榜排名初始值

for data in data_list:
    # 热榜排名
    order_list.append(order)
    # 热榜标题
    title = data['target']['title_area']['text']
    print(order, '热榜标题: ', title)
    title_list.append(title)
    # 热榜描述
    desc_list.append(data['target']['excerpt_area']['text'])
    # 热榜链接
    url_list.append(data['target']['link']['url'])
    # 热度值
    hot_value_list.append(data['target']['metrics_area']['text'])
    # 回答数
    answer_count_list.append(data['feed_specific']['answer_count'])
    order += 1

#拼接成输出文件
df = pd.DataFrame(
    {
        '热榜排名': order_list,
        '标题': title_list,
        '问题描述': desc_list,
        '热榜链接': url_list,
        '热度值': hot_value_list,
        '回答数': answer_count_list,
    }
)
#保存结果到csv文件
df.to_csv('知乎热榜爬取.csv', index=False,encoding='utf-8')
print('爬取结束！')



import os
print("当前工作目录：", os.getcwd())


