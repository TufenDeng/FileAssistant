import os
from pathlib import Path
import shutil
import json

class FileAssistantPro:
    #init函数，在创建对象的时候就运行
    def __init__(self, path, output_file):

        self.path = Path(path)
        self.output_file = output_file
        #输入不同的参数，可以实现不同配置
        
    def __str__(self):
        return f"文件助手(目录={self.path})"
        #这样print(FileAssistantPro)就是打印的这个

        
    def read_text_file(file_path):

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return f.read()

        except Exception as e:
            print(f"读取失败: {file_path}")
            print("错误:", e)

            return None
        
    def classify_and_move(self,file_name):
        if file_name.endswith(".txt"):
            return "文本文件"
        
        elif file_name.endswith(".pdf"):
            return "PDF文件"
        
        else:
            return "其他文件"    
        
    def save_rusult(self,output_file,content):
        try:
            with open(output_file,"a",encoding="utf-8") as op:
                op.write(content+"\n")
                
        except Exception as e:
            print("无法写入文件")
            
        return None
    
    def scan_file(self):
        print("开始扫描目录：",self.path)
        for file in os.listdir(self.path):
            file_type = self.classify_file(file)
            print(file,"->",file_type)
            if file.endswith(".txt"):
                content = self.read_text_file(file)
                
                if content:
                    self.save_rusult(f"{file}:{content}")
        print("扫描结束")
    
    
class FileAssistantUltra:
    
    def __init__(self,path):
        self.path=Path(path)
        
    def classify_and_move(self):
        for file in self.path.iterdir():#相当于之前的os.listdir,迭代目录中的文件；而且listdir返回的是字符串，而iterdir返回的是路径
            if file.is_file():
                suffix = file.suffx
                if suffix ==".txt":
                    target_dir = self.path/"txt_file"#/是作为拼接路径使用的，相当于/path/txt_file
                    
                elif suffix ==".pdf":
                    target_dir = self.path/"pdf_file"
                    
                else:
                    target_dir = self.path/"other_file"
                    
                target_path=target_dir/file.name
                
                shutil.move(str(target_path),str(file.name))
                
                print(f"已将{file.name}移动到{target_path}")
                
    
                    
                        
            