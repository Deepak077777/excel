# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def details(self):
#         print(self.age,self.name)
# g=person('deepak',43)
# g.details()
# num=int(input('enter your number:'))
# i=1
# while i<=num:
#     if i%2!=0:
#         print(i)
#     i+=1



# class parents:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def details(self):
#         print(self.name,self.age)
# class child:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def kid(self):
#         print(f'he is the son of karan-{self.name} age= {self.age}')
# g=parents('karan',43)
# g.details()
# s=child('mohit',13)
# s.kid()

# import requests
# import json
# def getdata():
#     data=requests.get('https://munnapassword.pythonanywhere.com/contact/')
#     # for i in data.json():
#     # print(f'{i.get('name')} and the email is {i.get('email')} and the id of a person is {i.get('id')}' )
# def postdata():
#     name=input('enter your name')
#     email=input('enter your email')
#     phone=input('enter your phonr')
#     messege=input('enter your messege')
#     data=requests.post('https://munnapassword.pythonanywhere.com/contact/',json={
#         'name':name,
#         'email':email,
#         'phone':phone,
#         'message':messege,
#     })
#     print(data.json())

# a=getdata()
# postdata()


# import requests
# def getwether():
#     key='a80e39d829c3e100c3e1a332d99ab6a9'
#     city=input('enter you city')
#     data=requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={key}&units=metric')

#     result=data.json()
#     print(result)
    
#     print(f'temperature:{result.get('main').get('temp')}')
#     print(f'humidity:{result.get('main').get('humidity')}')
# getwether()

# import numpy as np
# p=np.array([21,32,12,12,23,23,22,12])
# g=np.array([[12,23,34,45,56,56],[23,22,43,45,56,66]])
# # print(p.reshape(2,4))
# # g=p+10
# # print(g.mean())
# # print(g.std())

# for i in g:
#     for j in i:
#         print(j,end=" ")
#     print()


import pandas as pd
st=pd.DataFrame({
    "names" : [
    "Alice Johnson", "Bob Smith", "Charlie Brown", "Diana Clark",
    "Evan Lee", "Fiona Adams", "George King", "Hannah Davis",
    "Ian Miller", "Julia Stone", "Kevin Turner", "Laura Green",
    "Michael Reed", "Nina Bell", "Oscar White", "Paula Scott",
    "Quentin Ross", "Rachel Evans", "Sam Parker", "Tina Brooks"
],

"emails" : [
    "alice@example.com", "bob@example.com", "charlie@example.com", "diana@example.com",
    "evan@example.com", "fiona@example.com", "george@example.com", "hannah@example.com",
    "ian@example.com", "julia@example.com", "kevin@example.com", "laura@example.com",
    "michael@example.com", "nina@example.com", "oscar@example.com", "paula@example.com",
    "quentin@example.com", "rachel@example.com", "sam@example.com", "tina@example.com"
]
})

print(st)
print(st.head())
print(st.tail())
# ages = [
#     25, 30, 22, 28,
#     35, 27, 31, 26,
#     29, 24, 33, 21,
#     38, 23, 32, 27,
#     40, 28, 34, 22
# ]

# print(st.head())
# print(st.tail())