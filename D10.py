#json,一种统一的数据交换格式，用于不同语言、网页、AI传输数据
#格式与python的字典非常像
import json

data={
        "scan_path":"./",
        "output_file":"result.txt",
        "support_types":[
            ".txt",
            ".pdf"
        ]
}

with open("config.json","w",encoding="utf-8") as f:
    #dump，将python变为json文件，下面是标准格式（对象，文件，中文，缩进）
    json.dump(
        data,
        f,
        ensure_ascii=False,
        indent=4#
    )
    
#读取json，用load(文件)将json变成python
with open("config.json","r",encoding="utf-8") as f:
    config=json.load(f)

print(config)
print(config["name"])#获取配置项

#如果想要添加json内容
#字典里增加字段（在一个列表里继续添加）就遵循“读取-修改-写回”

with open("config.json","r",encoding="utf-8") as f:
    data=json.load(f)
    
data["test"]="addition"

with open("config.json","w",encoding="utf-8") as f:
    json.dump(
        data,
        f,
        ensure_ascii=False,
        indent=4
    )
    
#要注意json最外层是数组还是字典
    """
    数组：
    [
        {
            
        },
        {
            
        }
    ]
    """
    
#在数组里增加新对象，就用append({...})