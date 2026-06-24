#整合
import os
class File_Function:
    #扫描目录并识别文件类型
    def scan_and_classify(self,path):
        files = os.listdir(path)
        for file in files:
            if file.endswith(".txt"):
                print("文本类型")
            else:
                print("其他类型")
                
    #打印文本内容
    def read_file(self,file_path):
        with open(file_path,"r",encoding="utf-8") as f:
            content = f.read()
        return content
    
    #把输出处理到文本
    def save_results(self,file_path,content):
        with open(file_path,"a",encoding="utf-8") as f:
            f.write(content+'\n')
            
    #文件助手
    def file_assistant(self,path,output_file):
        for file in os.listdir(path):
            if file.endswith(".txt"):
                content = File_Function().read_file(file)
                File_Function().save_results(output_file,f"{file}:{content}")
                
                    
            
     
        
                    
    
                
    