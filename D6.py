#异常处理

#考虑可能出错的代码（try）和出错之后执行什么（except），以及无论是否出错都会执行（finally）

import os

class DealwithError:
    def simple_example(self):
        try:
            with open("abc.txt","r") as f:
                content = f.read()
                print(content)
        except:
            print("文件不存在")
            
        finally:
            print("example")

    #捕获异常     
    def capture_error(self):
        try:
            with open("abc.txt","r") as f:
                content=f.read()
        
        except Exception as e:
            print("发生错误：",e)
            
            return None