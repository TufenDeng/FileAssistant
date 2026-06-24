from D2 import function_test
class D3:
    #函数与模块化
    def ans(self,parameter):
        print(f"test:{parameter}")

    def add(self,a,b):
        return a+b

    #practice:扫描并分类

    def classify_file(self,file):
        
            if file.endswith(".txt"):
                return "文本类型"
            else:
                return "其他类型"
            
    def sort_and_classify_file(self,files):
        for file in files:
            file_type=self.classify_file(file)
            print(file,"->",file_type)

    #我在D2里写了一个文件扫描的模拟函数
if __name__ == "__main__":
    files=["a.txt","b.txt"]
    function_test().scan_files(files)#这才是正确的调用方式
           
    file_list=["a.txt","b.txt","c.pdf"]
    D3().sort_and_classify_file(file_list)

