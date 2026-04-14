# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。


# def print_hi(name):
#     # 在下面的代码行中使用断点来调试脚本。
#     print(f'Hi, {name}')  # 按 Ctrl+F8 切换断点。
#
#
# # 按装订区域中的绿色按钮以运行脚本。
# if __name__ == '__main__':
#     print_hi('PyCharm')

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm
import os
import requests
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("KIMI_API_KEY")
API_URL = "https://api.moonshot.cn/v1/chat/completions"
messages = [
        {
            "role": "system",
            "content":"你是专业的python工程师，只输出规范、可运行、带详细注释的Python代码，不闲聊、不解释、不写多余内容，严格遵循PEP8规范"
        }
]
def kimi_code_generator(requirement: str) ->str:
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type":"application/json"
    }
    messages.append({
            "role": "user",
            "content": f"请帮我写python代码：{requirement}"
        }
    )
    data = {
        "model": "moonshot-v1-8k",
        "messages": messages
    }
    response = requests.post(API_URL, headers=headers,json=data)
    response.raise_for_status()
    result = response.json()
    ai_response = result["choices"][0]["message"]["content"]
    messages.append({
        "role": "assistant",
        "content": ai_response
    })
    return ai_response
if __name__ == "__main__":
    print("欢迎使用kimi代码生成器")
    print("请输入您的需求，输入‘exit’退出程序")
    print("------------------------------------------------")

    while True:
        requirement = input("请输入您的需求：")
        if requirement.lower() == "exit":
            print("再见")
            break

        try:
            print("正在生成代码...")
            code = kimi_code_generator(requirement)
            print("生成的代码如下：")
            print("----------------------------------------------")
            print(code)
            print("----------------------------------------------")
        except Exception as e:
            print(f"错误：{e}")
            print("请检查您的 API 密钥是否正确，以及网络连接是否正常")


