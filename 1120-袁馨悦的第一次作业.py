#猜数
n=int(input())
left=0
right=100
count=0

while 1:
    mid=(left+right)//2
    print(mid)
    count+=1
    if n==mid:
        break
    elif n>mid:
        left=mid
    else :
        right=mid

print("最终猜测了",count,"次")


#列表
list=[5,3,2,1,0]
print(list)
#查询
print(list[3])
#添加
list.append(7)
print(list)
#删除
list.pop(3)
print(list)

del list[1]
print(list)
#修改
list[1]=100
print(list)
#插入
list.insert(4,20)
print(list)
#删除
list.remove(20)
print(list)


#元组
tuple=("Python",2,3.1,1,2,2,2)
#查询
t=tuple.index(1)
print(t)
#出现次数
c=tuple.count(2)
print(c)

#字典
dict={"张三":20,"李四":30,"王五":40}
#添加
dict["赵六"]=50
print(dict)
#修改
dict["张三"]=100
print(dict)
#删除
del dict["王五"]
print(dict)
#遍历
#对键
for key in dict.keys():
    print(key)
#对值
for value in dict.values():
    print(value)
#键值对
for key,value in dict.items():
    print(key,value)


#集合
list1=[1,2,3,4,5]
list2=[3,4,5,7,8]

set1=set(list1)
set2=set(list2)
#交集
print(set1&set2)
#并集
print(set1|set2)



