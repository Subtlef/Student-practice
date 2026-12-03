#print("你好")
if 0>1:
    n="jing"
    print('n' in n)#返回T/F，检查是否存在
    print(n.find('j'))#输出找到的首字符下标，否则输出-1
    print(n.index('in'))#和上一样，但找不到就报错
    m="Generate Pretrain Transformer"
    print(m.count('er'))#返回字符串出现次数
    print("hello WORLD".capitalize())#首字母大写、其余全部小写 -> Hello world
    #upper,lower变更为大写或小写。
    print(m.startswith("Gen"))#是否以某个字符串开头，是返回Ture，反之False
    #.endswith相反，检查尾部
    print("HELLO".isupper())#检查是否为全部大写，返回T/F
    #.islower()检查是否为小写，返回T/F

#py原字符不可变，返回新字符，不改变原来字符

#修改字符串(一样不改变原来字符)
if 0>1:
    print("GPT,Claude,Deepseek".replace('e','E',3))#最后参数一个为次数
    print("Python".split('t'))#分割字符串，以列表形式返回，返回值不包括分割的东西

#列表  list
if 0>1:
    lis=[1,2,3,4,'a']
    print(lis[4])
    print(lis[0:3])#可切片
    for i in lis:
        print(i)#是可迭代对象
    lis.append('one')#添加到最后
    lis.extend('two')#分散添加，必须为可迭代对象
    lis.insert(0,'three')#指定位置添加，添加位置有元素则原有元素往后移
    print(lis)
    lis=[0,1,2]
    lis[0]=1#根据下标更改
    #in 和 not in 和上面用法一样，用来查找
    #index 和 count 和字符串用法一样
    del lis[1]#删除指定元素
    del lis#删除列表
    lis=[1,2,3,4]
    lis.pop(2)#删除下标元素，不写默认删除最后一个
    print(lis)
    lis.remove(1)#删除指定元素，若没有就报错，默认只删除一个
    print(lis)

#排序
if 0>1:
    li=[1,33,2,44,3,5]
    li.sort()#从小到大排序
    print(li)
    li.reverse()#将列表倒置，不排序

#列表推导式 
if 0>1:
    li=[] 
    [li.append(i) for i in range(1,11)]
    print(li) 
    li=[] 
    [li.append(i) for i in range(1,11) if i % 2 != 0]

#元组 tuple
if 0>1:
    tua=(1,2,3,'a')
    print(type(tua))#元组不支持修改，只有一个元素时，元素末尾要加“，”号
    #可用下标，和列表一样

#字典 dict
if 0>1:
    dic={'name':'deepseek', 'age':'4'}
    #键名唯一，会被后面覆盖
    print(dic['name'])#不能通过下标，看未知名会报错
    print(dic.get('age','不存在'))#看未知名会返回NONE，可以自定义返回值
    dic['name']='GPT'#通过键名修改
    dic['sex']='male'#名字不存在就新增键
    del dic['sex']#删除键值对，不存在报错
    #del dic#删除字典
    dic.clear()#清空
    dic={'name':'deepseek', 'age':'4','sex':'male'}
    dic.pop('age')#删除键值对，不存在报错
    late=dic.popitem()#弹出最后一个，返回元组
    print(late)
    dic={'name':'deepseek', 'age':'4','sex':'male'}
    print(len(dic))#求长度，可用在列表，字符串
    print(dic.keys())#取出键名
    print(dic.values())#取出键值
    print("\n")
    [print(f'{k:<10}{v}') for k,v in dic.items()]

#集合 set
#if 0>1:
#无序，且元素唯一，可用于去重
s1={1,2,3,6,5}
