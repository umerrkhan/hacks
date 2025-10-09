import os
import datetime
import re
import shutil
import sys
import exifread
import time

def getModifiedDate(file_path):
    # Try reading from EXIF metadata
    with open(file_path, 'rb') as f:
        tags = exifread.process_file(f, stop_tag="EXIF DateTimeOriginal")
        date_taken = tags.get("EXIF DateTimeOriginal")
        
                
        
        if date_taken:
            date_taken = str(date_taken)
            #readable_time = datetime.datetime.fromtimestamp(date_taken).strftime('%Y-%m-%d %H:%M:%S')
            date_taken = re.sub(r'[^A-Za-z0-9]', '', date_taken)
            return date_taken

    # Fallback to file creation time
    try:
        modified_time = os.path.getmtime(file_path)
        readable_time = datetime.datetime.fromtimestamp(modified_time).strftime('%Y-%m-%d %H:%M:%S')
        modified_time = re.sub(r'[^A-Za-z0-9]', '', readable_time)
        
        return modified_time
        
    except Exception as e:
        print(f"Error reading file time: {e}")
        return None
        
   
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

current_directory = os.path.dirname(os.path.abspath(__file__))
drive=""
current_directory =""
file_types = []

if len(sys.argv) < 3:
    print("Usage: python rename-file-program.py [Drive] [Directory] [File Type] Example: python rename-file-program.py e: \"/All Pics/process\" JPG")
    sys.exit() 
else:
    drive = sys.argv[1]  
    current_directory=sys.argv[2]
    file_types.append(sys.argv[3])
    
print(f"{drive}")
print(f"{current_directory}")
print(f"{file_types}")

    
os.chdir(drive)


final_organized_folder = f"/organized"
    



for file_type in file_types:
    print(f"processing file type :{file_type}")
    
        
    for justfilenamewithExt in os.listdir(current_directory):
        ExistingFileNameWithPath = os.path.join(current_directory, justfilenamewithExt)
        if isFile(ExistingFileNameWithPath) and isFileExistswithExtenstion(ExistingFileNameWithPath,file_type):
            ExistingFilemodified_date = getModifiedDate(ExistingFileNameWithPath)
            purposedRenamedFullPathFileName = f"{current_directory}/{ExistingFilemodified_date}.{file_type}"            
            file_year = ExistingFilemodified_date[:4]
            final_move_dir = f"{final_organized_folder}/{file_type}/{file_year}/"
            createDirectoryifNotExists(final_organized_folder,f"{file_type}/{file_year}")
            purposedMoveFullPathFileName = f"{final_move_dir}/{ExistingFilemodified_date}.{file_type}"
            
            counter=1
            while isFileorFolderExists(purposedRenamedFullPathFileName) or isFileorFolderExists(purposedMoveFullPathFileName):
                purposedRenamedFullPathFileName = f"{current_directory}/{ExistingFilemodified_date}-{counter}.{file_type}"
                purposedMoveFullPathFileName = f"{final_move_dir}/{ExistingFilemodified_date}-{counter}.{file_type}"
                counter+=1       
            print(f"This is a file : {ExistingFileNameWithPath}, Year:{file_year}, Modified Date {ExistingFilemodified_date} and Purposed FileName : {purposedRenamedFullPathFileName}")
            os.rename(ExistingFileNameWithPath,purposedRenamedFullPathFileName)
              
            
            shutil.move(purposedRenamedFullPathFileName,final_move_dir)
        
