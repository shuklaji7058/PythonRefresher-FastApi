stream = {
    "Science": "Anish",
    "Commerce": "Ravi",
    "Arts": "Ritu",
    "Commerce": "Rinku"
}

stream["BCOM"] = "Ritesh"
# print(stream)
# stream.pop("Commerce")
# print(stream.keys())
for key in stream.keys():
    if key == "Science":
        print("Science is in stream")