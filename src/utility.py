from passlib.context import CryptContext

pwd = CryptContext(schemes=['bcrypt'], deprecated="auto")
def hash_pwd(password):
    return pwd.hash(password)