import psycopg2
from psycopg2 import OperationalError
from configProvider import ConfigProvider
from db_utils import *

import configparser
import os





def get_configs():
    config = configparser.ConfigParser()
    config.read(['configs/application.ini', 'configs/developer.ini'])
    return config

    
def write_data(conn):
    insert_locations(conn)
    insert_departments(conn)
    insert_employees(conn)
    insert_projects(conn)
    insert_employee_projects(conn)
    

if __name__ == "__main__":
    
    conf = get_configs()
    configs : ConfigProvider = ConfigProvider(conf)
    
    conn = create_connection(configs)
    create_tables(conn)
    
    write_data(conn)
    
    
    
    
