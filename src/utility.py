from passlib.context import CryptContext

pwd = CryptContext(schemes=['bcrypt'], deprecated="auto")
def hash_pwd(password):
    return pwd.hash(password)

def verify(password_plain,hashed_pass):
    return pwd.verify(password_plain,hashed_pass)