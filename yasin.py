input_dict = {
    "apple": "fruit",
    "banana": "fruit",
    "carrot": "vegetable",
    "tomato": "vegetable",
    "laptop": "technology"
}

def reverse_dict(input_dict):
    reverse_dict={}
    for key,value in input_dict.items():
        if value in reverse_dict:
            if isinstance(reverse_dict[value],list):
              reverse_dict[value].append(key)

            else:
                reverse_dict[value] = [reverse_dict[value], key]

        else:
            reverse_dict[value] = [key]

    return reverse_dict
output_dict=reverse_dict(input_dict)
print(output_dict)












