from fastapi import Depends

def get_current_user():
    return  {"username": "john_doe"}