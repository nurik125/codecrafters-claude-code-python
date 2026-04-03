import json

def txt_to_json(json_text):
    json_text = json_text.translate(str.maketrans('', '', '{} '))
    json_text = json_text.replace('\"', '').strip()    

    dic = {}
    key, value = json_text.split(':')
    dic[key] = value

    return dic

def read_file(path):
    with open(path, 'r') as file:
        file_content = file.read()
    return file_content    

if __name__ == "__main__":
    # pass
    import sys
    # print(read_file(sys.argv[1]))
    json_txt = "{\"file_path\": \"/path/to/file.txt\"}"
    print(txt_to_json(json_txt))
