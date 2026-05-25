import os
#specify the directory you want to list
directory_path =  '/New folder'

#list all files and directories in the specified path
contents = os.listdir(directory_path)
#print each item in the contents
for item in contents:
    print(item)
