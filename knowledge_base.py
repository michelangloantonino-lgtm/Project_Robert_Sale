"""
    知识库
"""

import os


import config_data as config
import hashlib

def check_md5(md5_str: str):
    """检查传入的md5字符串是否已经被处理过（查重）"""
    if not os.path.exists(config.md5_path):
        #如果文件不存在，那说明改md5值没有被处理过
        open(config.md5_path, "w", encoding='utf-8').close()
        return False
    else:
        for line in open(config.md5_path, "r", encoding='utf-8').readlines():
            line = line.strip() #处理字符串前后的空格和回车
            if line == md5_str:
                return True
        return False




def save_md5(md5_str: str):
    """将传入的md5字符串记录到文件内保存"""
    with open(config.md5_path, "a", encoding='utf-8') as f:
        f.write(md5_str + '\n')

def get_string_md5(input_str: str, encoding='utf-8'):
    """"将传入的字符串转换为md5字符串"""


    #将字符串转化为bytes字节数组
    str_bytes = input_str.encode(encoding=encoding)

    #创建md5对象
    md5_obj = hashlib.md5()#得到md5对象
    md5_obj.update(str_bytes)#更新md内容
    md5_hex = md5_obj.hexdigest()

    return md5_hex



class KnowledgeBaseService(object):

    def __init__(self):
        self.chroma = None
        self.slipter =None

if __name__ == '__main__':
    save_md5("71f03bf4dbad9398b6fab2a3dc261a4b")
    print(check_md5("71f03bf4dbad9398b6fab2a3dc261a4b"))








