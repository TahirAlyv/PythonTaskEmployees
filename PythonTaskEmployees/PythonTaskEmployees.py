from functools import reduce
import pandas as pd
from functools import reduce
from datetime import datetime


df = pd.read_excel("day2_dataset_map_filter_reduce.xlsx")
data_dict = df.to_dict(orient="records")

# print(data_dict)


#1) Map: 'Name' sütununu hamısını böyük hərflərə çevirərək yeni siyahı yaradın.

# new_list = list(map(lambda u: {**u, "Name": u["Name"].upper()}, data_dict))

# print(new_list)

#2) Map: 'SalaryAZN' dəyərlərini 10% artımla (round) yeni siyahıda göstərin.

# new_list = list(map(lambda s: {**s, "SalaryAZN": round(s["SalaryAZN"] * 1.1)}, data_dict))
# print(new_list)

#3) Filter: Yalnız 'City' = 'Baku' olan əməkdaşları seçin (sətir siyahısı).

# new_list= list(filter(lambda s: s["City"]=="Baku",data_dict))
# print(new_list)

#4) Filter: 'Age' >= 30 və 'Department' = 'Engineering' olanları çıxarın.
# new_list= list(filter(lambda s:  int(s["Age"]) >= 30,data_dict))
# print(new_list)

#5) Filter: 'Remote' = True və 'Performance' >= 80 olan sətirləri seçin.
# new_list= list(filter(lambda s: s["Remote"]==True and s["Performance"] >= 80,data_dict))
# print(new_list)

#6) Reduce: Bütün 'SalaryAZN' toplamını hesablayın.

# total_salary = reduce(lambda x, y: x + y["SalaryAZN"], data_dict, 0)
# print(total_salary)


#7) Reduce: 'SalaryAZN' üzrə maksimumu və minimumu tapın.

# maks_salary = reduce(lambda x, y: x if x > y["SalaryAZN"] else y["SalaryAZN"], data_dict, 0)
#print(maks_salary)

# min_salary = reduce(lambda x, y: x if x < y["SalaryAZN"] else y["SalaryAZN"], data_dict,maks_salary)
# print(min_salary)


#8) Map+Filter: 'Skills' içində 'python' olan əməkdaşların adlarını böyük hərflərlə qaytarın.

# python_users = list(filter(lambda s: "python" in s["Skills"].lower(), data_dict))
# print(python_users)

# new_list = list(map(lambda u: {**u, "Name": u["Name"].upper()}, data_dict))
# print(new_list)

#9) Map: 'JoinDate' dəyərlərini 'YYYY-MM' formatına salın.
# new_dates = list(map(lambda s: {**s,"JoinDate": datetime.strptime(s["JoinDate"], "%Y-%m-%d").strftime("%Y-%m")}, data_dict))
# print(new_dates)

#11) Map: 'Performance' balına görə kateqoriya təyin edin: 1-59='Low', 60-79='Medium', 80-100='High'.

# new_data = list(map(lambda s: {
#     **s,
#     "PerformanceCategory": (
#         "Low" if 1 <= s["Performance"] <= 59 else
#         "Medium" if 60 <= s["Performance"] <= 79 else
#         "High" if 80 <= s["Performance"] <= 100 else
#         "Unknown"
#     )
# }, data_dict))


# print(data_dict)

# new_data = list(map(lambda s: "Low" if 1 <= s["Performance"] <= 59 else "Medium" if 60 <= s["Performance"] <= 79 else  "High" if 80 <= s["Performance"] <= 100 else "Unknown", data_dict))
# # print(new_data)

# new_list= list(map(lambda x,y: {**x, "PerformanceCategory": y}, data_dict,new_data))
# print(new_list)


#12) Filter: 'Skills' içində 'django' VƏ 'docker' olan sətirləri çıxarın.

# new_list = list(filter(lambda s: 'docker' in s["Skills"].lower() or 'django' in s["Skills"].lower(), data_dict))
# print(new_list)


#13) Map: 'Age' → gələn il üçün yaş (Age+1) siyahısını yaradın.
# new_list = list(map(lambda s: {**s, "Age": int(s["Age"]) + 1}, data_dict))
# print(new_list)





#14) Filter+Map: 'Department' = 'Data' olanların maaşını 15% artırıb yeni siyahı yaradın.

# list_department= list(filter(lambda s: s["Department"]=="Data", data_dict))

# new_list= list(map(lambda s: {**s, "SalaryAZN":  round(s["SalaryAZN"] * 1.15, 2)}, data_dict))
# print(new_list)

#15) Bonus: 'Engineering' şöbəsində 'python' bilənlərin orta maaşını hesablayın.


 
# list_Engineering=list(filter(lambda s: s["Department"]=="Engineering" and "python" in s["Skills"], data_dict))

# total_salary = reduce(lambda x, y: x + y["SalaryAZN"], list_Engineering, 0)
# average = total_salary / len(list_Engineering)

# print(average)
