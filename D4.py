#文本操作
import os
class D4:
    def example(self):
        with open("example.txt","r",encoding="utf-8") as f:#r是只读文件
            content = f.read()
            print(content)#打印文本内容
                
            #with代表了安全操作，自动关闭文件，即使文件无法打开依旧可以执行下面的代码
                
        with open("output.txt","w",encoding="utf-8") as f:
            f.write("这是文本处理助手写入的内容")
            #a是追加模式        
            
        #列出目录文件
        files=os.listdir("./")# ./表示当前目录, ../表示上级目录， ./folder/表示当前目录下的所有子文件夹
        #os.listdir()这个函数可以获得指定目录下的文件
        for file in files:
            if file.endswith(".txt"):
                print(file,"是文本类型")

    def scan_text_files(self,path):
        files=os.listdir(path)
        for file in files:
            if file.endswith(".txt"):
                print("文本类型：",file)

    def read_txt(self,path):
        files=os.listdir(path)
        for file in files :
            if file.endswith(".txt"):
                with open(file,"r",encoding="utf-8") as f:
                    print(f.read())

if __name__ == "__main__":
    ex=D4()
    ex.scan_text_files("D:\code\Python Learning")
    ex.read_txt("D:\code\Python Learning")
    