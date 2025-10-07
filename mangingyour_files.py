import os
import datetime
import re
import shutil

def getModifiedDate(filenamewithPath):
    modified_time = os.path.getmtime(filenamewithPath)
    readable_time = datetime.datetime.fromtimestamp(modified_time).strftime('%Y-%m-%d %H:%M:%S')
    file_timestamp = re.sub(r'[^A-Za-z0-9]', '', readable_time)
    return file_timestamp
    
def isFileorFolderExists(mypath):
    if os.path.exists(mypath):
        return True
    else:
        return False
        
def isFile(mypath):
    if os.path.isdir(mypath):
        return False
    else:
        return True
def isFileExistswithExtenstion(myfile,file_type):
     if myfile.endswith(file_type):
         return True
     else:
         return False
         
def createDirectoryifNotExists(current_dir,FileType):
    directorypath = f"{current_dir}/{FileType}"
    if not(os.path.isdir(directorypath)):
        os.mkdir(f"{directorypath}")

# Specify the directory you want to scan

current_directory = os.path.dirname(os.path.abspath(__file__))
os.chdir('D:')
current_directory = "/2020-professional"


print(current_directory)
file_types = ["PNG","JPEG","txt"]

for file_type in file_types:
    print(f"processing file type :{file_type}")
    
    createDirectoryifNotExists(current_directory,file_type)    
    for justfilenamewithExt in os.listdir(current_directory):
        ExistingFileNameWithPath = os.path.join(current_directory, justfilenamewithExt)
        if isFile(ExistingFileNameWithPath) and isFileExistswithExtenstion(ExistingFileNameWithPath,file_type):
            ExistingFilemodified_date = getModifiedDate(ExistingFileNameWithPath)
            purposedRenamedFullPathFileName = f"{current_directory}/{ExistingFilemodified_date}.{file_type}"
            purposedMoveFullPathFileName = f"{current_directory}/{file_type}/{ExistingFilemodified_date}.{file_type}"        
            counter=1
            while isFileorFolderExists(purposedRenamedFullPathFileName) or isFileorFolderExists(purposedMoveFullPathFileName):
                purposedRenamedFullPathFileName = f"{current_directory}/{ExistingFilemodified_date}-{counter}.{file_type}"
                purposedMoveFullPathFileName = f"{current_directory}/{file_type}/{ExistingFilemodified_date}-{counter}.{file_type}"
                counter+=1       
            print(f"This is a file : {ExistingFileNameWithPath} and Modified Date {ExistingFilemodified_date} and Purposed FileName : {purposedRenamedFullPathFileName}")
            os.rename(ExistingFileNameWithPath,purposedRenamedFullPathFileName)
            file_type_dir = f"{current_directory}/{file_type}"
            shutil.move(purposedRenamedFullPathFileName,file_type_dir)
        
