# # import csv
# # with open('weather_data.csv') as data_file:
# #     data = csv.reader(data_file)
# #     temperature = []
# #     for row in data:
# #         if row[1] != 'temp':
# #             temperature.append(int(row[1]))
# #     print(temperature)
    
# #PANDAS
# #its python data analyssi library.

# import pandas as pd
# data = pd.read_csv('weather_data.csv')
# print(data['temp'])

# series = data['temp']
# # #into list
# # data_list = data["temp"].to_list()
# # print(data_list)
# # #average tempurature
# # avg = sum(data_list)/len(data_list)
# # print(f"{avg:.2f}")
# # #mean
# # data_mean = data["temp"].mean()
# # print(f"{data_mean:.2f}")
# # #median
# # data_median = data["temp"].median()
# # print(f"{data_median:.2f}")
# # #mode
# # data_mode =data['temp'].mode()
# # #get data in row
# # print(data[data.day == "Monday"])
# # print(data[data.temp == data.temp.max()])

# #monday condition
# monday = data[data.day == "Monday"]
# print(monday.temp)
# monday_temp = int(monday.temp[0])
# print(f"Monday's temperature in Fahrenheit: {(monday_temp*1.8)+32}")

# data_dict = {
#     "students": ["Amy", "James", "Angela"],
#     "scores": [76, 56, 65]
# }

# data = pd.DataFrame(data_dict).to_csv("new_data.csv")

import pandas as pd
data = pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
color_grey = len(data[data["Primary_Fur_Color"] == "Gray"])
color_black = len(data[data["Primary_Fur_Color"] == "Black"])
color_cinnamon = len(data[data["Primary_Fur_Color"] == "Cinnamon"])

print(color_grey)
print(color_black)
print(color_cinnamon)