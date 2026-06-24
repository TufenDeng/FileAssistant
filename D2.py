class function_test:  
        
    def scan_files(self,files):
        for file in files:
            print("扫描文件：",file)
    #self代表对象本身，用来接收实例对象，因为类中的方法可能需要访问对象的属性和其他方法
            
if __name__ =="__main__":           
    #条件判断
    age=int(input("请输入年龄："))
    if age<18:
        print("未成年滚出去")
    else:
        print("进去吧小大人")

    #循环
    for i in range(6):
        print("第",i+1,"次打印")
        
        
    count = 0
    while count<3:
        print(count,"次")
        count  += 1
        

    #循环模拟文件批量处理
    files=["a1.txt","a2.txt","a3.txt"]
    for file in files:
        print("处理文件：",file)

    #practice:扫描文件列表
    files_2=["a.txt","b.docx","x.pdf"]
    for file in files_2:
        if file.endswith("txt"):
            print(file,"是文本文件")
        else:
            print(file,"是其他类型")
            
