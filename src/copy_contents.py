import os
import shutil

def copy_folder(source:str, destination:str) -> None:
    if os.path.isdir(source):
        if os.path.isdir(destination):
            shutil.rmtree(destination)
        os.makedirs(destination)
        if os.listdir(source):
            copy_recurse(source, destination)
        else:
            print("empty source directory")
            return
    else:
        raise ValueError("invalid source not a directory")

def copy_recurse(source:str, destination:str)-> None:
    print(f"source: {source}, destination: {destination}")
    if os.path.isdir(source):
        internals = os.listdir(source)
        print(f"internals: {internals}")
        if not internals:
            return
        for internal in internals:
            print(f'internal: {internal}')
            new_source = os.path.join(source, internal)
            new_destination = os.path.join(destination, internal)
            if os.path.isfile(new_source):
                print("file recurse")
                copy_recurse(new_source, new_destination)
            else:
                print("folder recurse")
                os.mkdir(new_destination)
                print(f"made directory: {new_destination}")
                copy_recurse(new_source, new_destination)
    else:
        shutil.copy(source, destination)
