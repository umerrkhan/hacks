import os
import datetime
import re
import shutil
import sys
import exifread
import time

def getFileDate(file_path):
    # Try reading from EXIF metadata
    with open(file_path, 'rb') as f:
        tags = exifread.process_file(f, stop_tag="EXIF DateTimeOriginal")
        date_taken = tags.get("EXIF DateTimeOriginal")                               
        if date_taken:
            date_taken = str(date_taken)
            #readable_time = datetime.datetime.fromtimestamp(date_taken).strftime('%Y-%m-%d %H:%M:%S%f')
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
        
   
def isFileorDirectoryExists(drive,mypath):
    os.chdir(drive)
    if os.path.exists(mypath):
        return True
    else:
        return False
        
def isFileendswithspecifiedExt(drive,fullfilepathwithextenstion,file_type):
    os.chdir(drive)
    if fullfilepathwithextenstion.endswith(file_type.lower()) or fullfilepathwithextenstion.endswith(file_type.upper()):
         return True
    else:
        print(f"{fullfilepathwithextenstion}")
        return False
         
def createDirectoryifNotExists(drive,dirpath):
    os.chdir(drive)
    msg=""
    directorypath = f"{dirpath}"
    if not(os.path.isdir(directorypath)):
        os.makedirs(f"{directorypath}", exist_ok=True)
        msg = "Directory Created"
    else:
        msg = ""        
    return msg

current_directory = os.path.dirname(os.path.abspath(__file__))
sourcedrive=""
sourcedirectory =""
filetype = ""
destinationdrive=""
destinationdirectory=""
Total_files_Processed=0

if len(sys.argv) == 6:
    sourcedrive = sys.argv[1]  
    sourcedirectory=sys.argv[2]
    destinationdrive=sys.argv[3]  
    destinationdirectory=sys.argv[4]    
    filetype=sys.argv[5]
else:
    print(f"Required 6 Arguments and found {len(sys.argv)}.\n Usage: python rename-file-program.py [Source Drive] [Source Directory] [Destination Drive] [Target Directory] [File Type] \n Example: rename-file-program.py e: /source_files/ e: /destination_files/ JPG")
    print(f"Source Drive: {sourcedrive}")
    print(f"Source Directory: {sourcedirectory}")
    print(f"Destination Drive: {destinationdrive}")
    print(f"Destination Directory: {destinationdirectory}")
    print(f"File Type:{filetype}")
    sys.exit() 

if isFileorDirectoryExists(sourcedrive,sourcedirectory):
    for readfilenamewithExt in os.listdir(sourcedirectory):        
        readfilenamewithExtFullPath = os.path.join(sourcedirectory, readfilenamewithExt)        
        filenamecounter=0
        if not(isFileendswithspecifiedExt(sourcedrive,readfilenamewithExtFullPath,filetype)):
            print(f"skiping {readfilenamewithExt} as Only Processing {filetype} at the moment")
        else:
            readfileDate = getFileDate(readfilenamewithExtFullPath)
            file_year = readfileDate[:4]        
            NewPropsedFileName = f"{readfileDate}.{filetype}"
            NewPropsedFileNamewithsourcePath = f"{sourcedirectory}{NewPropsedFileName}"
            DestinationPath = f"{destinationdirectory}{filetype}/{file_year}"
            NewPropsedFileNamewithDestinationPath = f"{DestinationPath}/{NewPropsedFileName}"
            createDirectoryifNotExists(destinationdrive,DestinationPath)
            while isFileorDirectoryExists(sourcedrive,NewPropsedFileNamewithsourcePath) or isFileorDirectoryExists(destinationdrive,NewPropsedFileNamewithDestinationPath):
                filenamecounter+=1
                NewPropsedFileName = f"{readfileDate}-{filenamecounter}.{filetype}"
                NewPropsedFileNamewithsourcePath = f"{sourcedirectory}/{NewPropsedFileName}"
                NewPropsedFileNamewithDestinationPath = f"{DestinationPath}/{NewPropsedFileName}"                
            Total_files_Processed+=1
            print(f"file Path: {readfilenamewithExtFullPath}")
            print(f"file Name: {readfilenamewithExt}")
            print(f"file date: {readfileDate}")
            print(f"file Year:{file_year}")
            print(f"New Propsed File Name               :{NewPropsedFileName}")
            print(f"New Propsed File Name (source)      :{NewPropsedFileNamewithsourcePath}")
            print(f"New Propsed File Name (Destintion)  :{NewPropsedFileNamewithDestinationPath}")
            os.rename(readfilenamewithExtFullPath,NewPropsedFileNamewithsourcePath)
            shutil.move(NewPropsedFileNamewithsourcePath,DestinationPath)        
    print(f"Total Files Processed:{Total_files_Processed}")    
else:
    print(f"Source Diectory Not Found: {sourcedirectory}")
    exit(0)
    
    
