import bcrypt


class HashProvider:
    
    def __init__(self):
        pass
    
    def hash(self, input):
        pass
    
    
class BcryptHashProvider(HashProvider):
    
    def __init__(self):
        super().__init__()
    
    def hash(self, input):
        super().hash(input)
        bytes = input.encode("utf-8")
        salt = bcrypt.gensalt()
        hashed_bytes = bcrypt.hashpw(bytes, salt)
        hashed_str = hashed_bytes.decode("utf-8")
        return hashed_str
    
    def verify_hash_password(self,db_password, user_input):
        user_bytes = user_input.encode("utf-8")
        db_bytes = db_password.encode("utf-8")
        result = bcrypt.checkpw(user_bytes, db_bytes)
        return result
