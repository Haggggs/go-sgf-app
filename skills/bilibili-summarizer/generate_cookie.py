#!/usr/bin/env python3
"""
生成B站Cookie文件
"""

import http.cookiejar
import os
from pathlib import Path


def create_cookies_file(sessdata, bili_jct, dede_user_id, output_path='cookies.txt'):
    """
    创建Netscape格式的Cookie文件
    
    参数:
        sessdata: B站SESSDATA值
        bili_jct: B站bili_jct值
        dede_user_id: B站用户ID
        output_path: 输出文件路径
    """
    cj = http.cookiejar.MozillaCookieJar(output_path)
    
    # SESSDATA - 主要登录凭证
    cookie1 = http.cookiejar.Cookie(
        version=0,
        name='SESSDATA',
        value=sessdata,
        port=None,
        port_specified=False,
        domain='.bilibili.com',
        domain_specified=True,
        domain_initial_dot=True,
        path='/',
        path_specified=True,
        secure=False,
        expires=1777387027,  # 约2026年过期
        discard=False,
        comment=None,
        comment_url=None,
        rest={'HttpOnly': None},
        rfc2109=False
    )
    
    # bili_jct - CSRF防护
    cookie2 = http.cookiejar.Cookie(
        version=0,
        name='bili_jct',
        value=bili_jct,
        port=None,
        port_specified=False,
        domain='.bilibili.com',
        domain_specified=True,
        domain_initial_dot=True,
        path='/',
        path_specified=True,
        secure=False,
        expires=1777387027,
        discard=False,
        comment=None,
        comment_url=None,
        rest={},
        rfc2109=False
    )
    
    # DedeUserID - 用户ID
    cookie3 = http.cookiejar.Cookie(
        version=0,
        name='DedeUserID',
        value=dede_user_id,
        port=None,
        port_specified=False,
        domain='.bilibili.com',
        domain_specified=True,
        domain_initial_dot=True,
        path='/',
        path_specified=True,
        secure=False,
        expires=1777387027,
        discard=False,
        comment=None,
        comment_url=None,
        rest={},
        rfc2109=False
    )
    
    cj.set_cookie(cookie1)
    cj.set_cookie(cookie2)
    cj.set_cookie(cookie3)
    
    cj.save(ignore_discard=True, ignore_expires=True)
    print(f"Cookie文件已保存: {output_path}")


def main():
    """交互式创建Cookie文件"""
    print("="*50)
    print("B站Cookie文件生成工具")
    print("="*50)
    print()
    print("请从浏览器获取以下Cookie值:")
    print("1. 登录B站网页版")
    print("2. 按F12打开开发者工具")
    print("3. 切换到Network标签，刷新页面")
    print("4. 在任意请求中找到Cookie字段")
    print("5. 复制SESSDATA、bili_jct、DedeUserID的值")
    print()
    
    sessdata = input("输入SESSDATA: ").strip()
    bili_jct = input("输入bili_jct: ").strip()
    dede_user_id = input("输入DedeUserID: ").strip()
    
    if not all([sessdata, bili_jct, dede_user_id]):
        print("错误: 所有字段都必须填写")
        return
    
    output_path = input(f"保存路径 (默认: ./cookies.txt): ").strip() or "cookies.txt"
    
    create_cookies_file(sessdata, bili_jct, dede_user_id, output_path)
    print(f"\nCookie文件已生成: {os.path.abspath(output_path)}")
    print("现在可以使用 summarize_video.py 下载视频字幕了")


if __name__ == '__main__':
    main()
