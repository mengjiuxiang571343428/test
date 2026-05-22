# 进阶版 1：带地址栏的简单浏览器
# 需要安装: pip install pywebview

import webview
import tkinter as tk

class SimpleBrowser:
    def __init__(self):
        self.window = webview.create_window('简单浏览器', 'https://www.baidu.com')

        # 创建 tkinter 窗口作为控制栏
        self.root = tk.Tk()
        self.root.title("控制栏")

        # 地址输入框
        self.url_entry = tk.Entry(self.root, width=50)
        self.url_entry.pack(side=tk.LEFT, padx=5, pady=5)
        self.url_entry.insert(0, "https://www.baidu.com")

        # 跳转按钮
        go_button = tk.Button(self.root, text="访问", command=self.load_url)
        go_button.pack(side=tk.LEFT, padx=5)

    def load_url(self):
        url = self.url_entry.get()
        if not url.startswith("http"):
            url = "https://" + url
        self.window.load_url(url)

    def run(self):
        # 同时启动 webview 和 tkinter
        webview.start(gui='tkinter', debug=True)
        self.root.mainloop()


if __name__ == '__main__':
    browser = SimpleBrowser()
    browser.run()


# 下一步我们可以做：
# 1. 前进 / 后退 按钮
# 2. 多标签页（接近真正浏览器）
# 3. 使用 Chromium 内核（更强大）
