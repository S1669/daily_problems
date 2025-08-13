

class ConfigProvider():
    
    def __init__(self,config):
        self._db_name = config.get("Database", "db_name")
        self._user= config.get("Database", "user")
        self._password= config.get("Database", "password")
        self._host= config.get("Database", "host")
        self._port= config.get("Database", "port")
        
    @property
    def db_name(self):
        return self._db_name

    @property
    def user(self):
        return self._user

    @property
    def password(self):
        return self._password

    @property
    def host(self):
        return self._host

    @property
    def port(self):
        return self._port
    
    