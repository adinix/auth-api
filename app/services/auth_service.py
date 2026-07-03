# bcrypt + JWT logic
import jwt
import datetime


class TokenProvider:
    def __init__(self, secret_key, algorithm):
        self.secret_key = secret_key
        self.algorithm = algorithm
    
    def token_generate(self, payload):
        pass
    
    def token_decode(self, token):
        pass
    
    
class JwtProvider(TokenProvider):
    def __init__(self, secret_key, algorithm):
        super().__init__(secret_key, algorithm)
        
    def token_generate(self, payload):
        super().token_generate(payload)
        token = jwt.encode(payload, self.secret_key, self.algorithm )
        return token
        
    def token_decode(self, token):
        super().token_decode(token)
        return jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
