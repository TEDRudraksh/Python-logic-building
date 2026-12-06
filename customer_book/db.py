
import json
import os

class DB:


    @classmethod
    def get_data(cls):
        with open("db.json","r") as f:
            data = json.load(f)
            return data

        
    @classmethod
    def insert(cls, user, contact):

        if os.path.exists("db.json"):
            with open("db.json", "r") as f:
                data = json.load(f)
        else:
            data = {}

        if user not in data:
            data[user] = []

        data[user].append(contact)


        with open("db.json", "w") as f:
            json.dump(data, f, indent=4)

    @classmethod
    def update(cls, user, file):

        if os.path.exists("db.json"):
            with open("db.json", "r") as f:
                data = json.load(f)
        else:
            raise FileNotFoundError

        data[user] = file

        with open("db.json", "w") as f:
            json.dump(data, f, indent=5)


    @classmethod
    def read(cls,user):

       if os.path.exists("db.json"):
            with open("db.json","r") as f:
                data = json.load(f)

            return data[user]


    @classmethod
    def delete(cls,user,file):

        if os.path.exists("db.json"):
            with open("db.json", "r") as f:
                data = json.load(f)
        else:
            raise FileNotFoundError

        data[user].remove(file)


        with open("db.json", "w") as f:
            json.dump(data, f, indent=5)


        

    @classmethod
    def exist_or_not(cls,user,phone):
        if os.path.exists("db.json"):
            with open("db.json", "r") as f:
                data = json.load(f)
        else:
            raise FileNotFoundError

        if data:
            for exist in data[user]:
                if exist["phone"] == phone:
                    return False
                else:
                    return True
        else:
            return True