import hashlib
import json
import os


def hash_calculator(filepath):
    sha256 = hashlib.sha256()
    with open(filepath, 'rb') as f:
        while chunk := f.read(4096):
            sha256.update(chunk)
    return sha256.hexdigest()

def savehashes(filename):
    with open("hashes.json",'w') as file:
        json.dump(filename,file)

def loadhashes():
    try:
        with open("hashes.json",'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

def scannindirectory(directory):
    file_hashes={}
    for root, dirs, files in os.walk(directory):
        for file in files:
            path = os.path.join(root,file)
            file_hashes[path]=hash_calculator(path)
    return file_hashes

def integrity_check(old_hash,new_hash):
    for file in old_hash:
        if file not in new_hash:
            print(f"{file} is deleted")
        elif old_hash[file] != new_hash[file]:
            print(f"{file} is modified")
    for file in new_hash:
        if file not in old_hash:
            print(f"{file} is new")


directory= "test_folder"
old_hash=loadhashes()
new_hash=scannindirectory(directory)
if not old_hash:
    print("saving some baseline hashes")
    savehashes(new_hash)
else:
    print("checking the integrity of the file")
    integrity_check(old_hash,new_hash)
