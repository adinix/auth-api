from .hash_service import BcryptHashProvider

class UserService:
    def __init__(self, db):
        self.hash_provider = BcryptHashProvider()
        self.db = db
        
    def create_user(self, username, password):
        hashed_password = self.hash_provider.hash(password)
        self.db.create_user(username, hashed_password)
        
    def load_user(self, username, password):
        result = self.db.find_user(username, password)
        if result:
            if self.hash_provider.verify_hash_password(result["password"], password):
                return result
