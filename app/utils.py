import json

def read_file(path):
    with open(path, 'r') as file:
        file_content = file.read()
    return file_content    

def write_file(path, content):
    with open(path, 'w') as file:
        file.write(content)
    return "File overwritten successfully!"

if __name__ == "__main__":
    pass
    # import sys
    # print(read_file(sys.argv[1]))
    # json_txt = "{\"file_path\": \"/path/to/file.txt\"}"
    # print(txt_to_json(json_txt))
