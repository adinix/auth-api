from pathlib import Path
import json
from ..config import Config


class UserStore:
    def __init__(self):
        pass
    
    def create_user(self, username, password):
        pass
    
    def find_user(self, username, password):
        pass
    
    def find_user_by_id(self, id):
        pass


class UserFileStore(UserStore):
    def __init__(self, path):
        super().__init__()
        self.path = path
        
    def create_user(self, username, password):
        super().create_user(username, password)
        if Path(f"{self.path}/users/index/username/{username}.txt").exists():
            raise Exception("User is already existed")
        id = -1
        path = f"{self.path}/users/id.txt"
        
        with open(path) as f:
            id = int(f.read().strip()) + 1
            
        with open(path, "w") as f:
            f.write(str(id))
            
        data = {
            "id" : id,
            "username": username,
            "password": password
        }
        path_data = f"{self.path}/users/data/{id}.json" 
        
        with open(path_data, "w") as f:
            json.dump(data, f, indent=2)
            
        path_index = f"{self.path}/users/index/username/{username}.txt"
        
        with open(path_index, "w") as f:
            f.write(str(id))

    def find_user(self, username, password):
        id = -1
        username_path = f"{Config.DB_PATH}/users/index/username/{username}.txt"
        if not Path(username_path).exists():
            return None
        with open(username_path) as f:
            id = json.load(f)
        id_path = f"{Config.DB_PATH}/users/data/{id}.json"
        with open(id_path) as f:
            result = json.load(f)
            return result

    def find_user_by_id(self, id):
        data_path = f"{Config.DB_PATH}/users/data/{id}.json"
        if not Path(data_path).exists():
            return None
        with open(data_path) as f:
            data = json.load(f)
            return data
