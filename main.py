# def son(son1:int,son2:int)->float:
#     yigindi=(son1+son2)
#     return yigindi
# print(son(5,20))
# 2.
# def uzunlik(matn:str)->str:
#     return len(matn)
# print(uzunlik("Sardor"))
# # 3.
# # def sonli(son1:int,son2:int)->float:
# #     faktorial=son1*son2
# #     return faktorial
# # print(sonli(5,10))
# # 4.
# 5.
# def sonlar(list1)->str:
#     list2=[]
#     for i in list1:
#         if i%2==0:
#             list2.append(i)
#             return list2
# royxat=(1,2,3,4,5,-2,-5)
# print(sonlar(royxat))
# 6.
# def teskari(matn:str)->str:
#     return matn[::-1]
# print(teskari("salo"))
# 7.
# def sonni(son1:int,son2:int)->float:
#     daraja=son1**son2
#     return daraja
# print(sonni(5,2))
# 8.
# # def katta(matn1:str)->str:
# #   umumiy=katta.capitaliaze(matn1)
# #     return umumiy
# # print(katta('ali'))
# 9.
# list2=[1,2,3,4,5,87,21,90,100]
# def engkatta(list2:list)->int:
#     katta=list2[0]
#     for i in list2:
#         if katta<=i:
#             katta=i
#     return katta
# print(engkatta(list2))
# 10.
# set1=set([15,15,16,12,12,13,18,28])
# def qalesan(set1:set)->int:
#     return qalesan
# print(qalesan(set1))
#11.
# def takrorlanmaydigan_son(royxat):
#     list2=[]
#     for i in list1:
#         if i not list2:
#             list2.append(i)я
#     return list2
#     royxat=[1,2,3,4,4,5,5,6,7,8]
# print(takrorlanmaydigan_son(royxat))
# 12.
# def matnlar(matn1:str)->str:
#     return len(matn1)
# print(matnlar("hello"))
# 13.
# royxat=[1,2,3,4]
# def son(royxat:int)->float:
#     ortaqiymat=(royxat)/4
#     return ortaqiymat
# print(son(royxat))
# 14.
# def birlashtirish(list3:str,list4:str)->str:
#     return list3+list4
# print(birlashtirish("Sardor","Qalesan w"))
# 15.
# def musbat(list5):
#     for i in list5:
#         if i>0:
#             print(i)
#     return list5
# royxat2=[1,2,3,4,5,-1,-2,-3,-4,-5]
# print(musbat(royxat2))
# 16.
# list6=[100,200,243,24,23,5,57,5,45]
# def yigindi(list:int)->int:
#     yigindi=0
#     for i in list:
#         yigindi+=i
#     return yigindi
# print(yigindi(list6))
# 17.
# def engkop(matn1:str)->int:
#     return matn1.count("a")
# print(engkop("Sardor qalesan"))
# 18.
# set1={15,12,13,154,1,2,3,4,5,6,7,8,9,10}
# set2={15,12,13,154,1,2,3,4,5,100,200,300}
# print(set1.intersection(set2))
# 19.
# def prime_number(son:int)->str:
#     if son<2:
#         return f'Tub son emas'
#     else:
#         for i in range(2,son,1):
#             if son%i==0:
#                 return f'Tub emas'
#             else:
#                 continue
#         else:
#             return f'Tub son'

# print(prime_number(15))
# print(prime_number(13))
# print(prime_number(3))
# print(prime_number(11))
# print(prime_number(27))
# 20.
# list8=[14,12,13,15,16,17,18,19,20].sort()
# def unikal(list8:list)->list:
#     for i in list8:
#         return unikal
       
# royxat3=[14,105,1,2,3,28,39,405,5]
# royxat3.sort()
# print(royxat3)
# print(unikal(royxat3))
# 21.
# ism=input("Ismingizni kiriting")
# baholar=int(input("Baholaringizni kiriting"))
# def ism_baholar(ism:str,baho1:int,baho2:int,baho3:int)->float:
#     ortabaho=(baho1+baho2+baho3)/3
#     return ortabaho
# print(ism_baholar("Sardor",5,4,3))