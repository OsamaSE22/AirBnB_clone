#!/usr/bin/env python3
import uuid
from datetime import datetime
from time import sleep

'''
This is the Parent class/model that all other classes
inherit from.
It contains the common methods and attributes
that all other classes will need.
'''

class BaseModel:
    all=[]
    def __init__(self):
        self._id = self.generate_user_id()
        self._created_at = self.generate_creation_time()
        self._updated_at = self.generate_updating_time()
        self.__class__.all.append(self)

    @staticmethod
    def generate_user_id():
        return str(uuid.uuid4())
    @staticmethod
    def generate_creation_time():
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    @staticmethod
    def generate_updating_time():
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
    @property
    def id(self):
        return self._id

    @property
    def created_at(self):
        return self._created_at
    @property
    def updated_at(self):
        return self._updated_at
    def __str__(self):
        return f"[{self.__class__.__name__}] (<{self.id}>) <{self.__dict__}>"
    def __repr__(self):
        return f"{self.__class__.__name__}({self.id}, {self.created_at}, {self.updated_at})"
    def save(self):
        self._updated_at = self.generate_updating_time()
        return self._updated_at

    def to_dict(self):
        d = self.__dict__.copy()
        d["__class__"] = self.__class__.__name__
        return d
obj1 = BaseModel()
print(obj1.to_dict())





