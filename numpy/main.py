import pandas as pd
import json

s = pd.Series([1, 3, 4, 5, 6, 7 ,8])
df = pd.DataFrame({
    "name": ["abc", "xyz", "kbc", "dtu", "mno", "pqr", "stu", "vwx", "yza", "bcd", 
             "efg", "hij", "klm", "nop", "qrs", "tuv", "wxy", "zab", "cde", "fgh"],
    "email": ["abc@gmail.com", "xyz@gmail.com", "kbc@gmail.com", "dtu@gmail.com", "mno@gmail.com", 
              "pqr@gmail.com", "stu@gmail.com", "vwx@gmail.com", "yza@gmail.com", "bcd@gmail.com", 
              "efg@gmail.com", "hij@gmail.com", "klm@gmail.com", "nop@gmail.com", "qrs@gmail.com", 
              "tuv@gmail.com", "wxy@gmail.com", "zab@gmail.com", "cde@gmail.com", "fgh@gmail.com", 
              ],
    "age": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 
            11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
})


my_data =df.to_json('deepak.json')
print(my_data)

df = pd.read_excel('deepak.xlsx')
df['password']=df['name'] + '123'
for i in df['password']:
    print(i)
df.to_json('deepak.json',index=False)