from pathlib import Path

#Path具有强大的路径功能

path = Path("txt_files")#默认在当前目录，规定了新文件夹的名字
path.mkdir(exist_ok=True)#在路径下面创建文件夹，名字为txt_files

#相当于
Path("txt_files").mkdir(exist_ok=True)
# mkdir = make directory

for file in path.iterdir():#获取目录下的文件
    print(file.name)
    print(file.suffix)#获取后缀
    print(file.is_file())#是不是文件
    print(file.is_dir())#是不是目录
    
import shutil#文件移动
shutil.move("a1.txt","txt_files/a1.txt")