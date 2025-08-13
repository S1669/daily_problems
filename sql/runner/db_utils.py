


import psycopg2
from psycopg2 import OperationalError
from psycopg2.extras import execute_values
from faker import Faker
import random


from datetime import date, timedelta


from configProvider import ConfigProvider


def create_connection(config :ConfigProvider) : 
    try:
        conn = psycopg2.connect(
            dbname=config.db_name,
            user=config.user,
            password=config.password,
            host=config.host,
            port=config.port
        )
        return conn
    except OperationalError as e:
        print(f"Error: {e}")
        return None
    
def create_tables(conn):
    
    curr = conn.cursor()
    
    print("create tables if not exits")
    curr.execute("""
    CREATE TABLE IF NOT EXISTS locations (
      location_id SERIAL PRIMARY KEY, city TEXT, state TEXT, country TEXT);
    CREATE TABLE IF NOT EXISTS departments (
      dept_id SERIAL PRIMARY KEY, dept_name TEXT, location_id INT REFERENCES locations);
    CREATE TABLE IF NOT EXISTS employees (
      emp_id SERIAL PRIMARY KEY, name TEXT, dept_id INT REFERENCES departments,
      salary NUMERIC, manager_id INT REFERENCES employees(emp_id), hire_date DATE);
    CREATE TABLE IF NOT EXISTS projects (
      proj_id SERIAL PRIMARY KEY, proj_name TEXT, start_date DATE, end_date DATE, dept_id INT REFERENCES departments);
    CREATE TABLE IF NOT EXISTS employee_projects (
      emp_id INT REFERENCES employees, proj_id INT REFERENCES projects,
      assigned_date DATE, hours_weekly INT, PRIMARY KEY (emp_id, proj_id));
    """)
    
    conn.commit()

    print("successfully created tables")
    
fake = Faker()

def insert_locations(conn, n=1000):
    cur = conn.cursor()
    records = [(fake.city(), fake.state(), fake.country()) for _ in range(n)]
    execute_values(
        cur,
        "INSERT INTO locations (city, state, country) VALUES %s",
        records
    )
    conn.commit()

def insert_departments(conn, n=1000):
    cur = conn.cursor()
    cur.execute("SELECT location_id FROM locations")
    loc_ids = [row[0] for row in cur.fetchall()]
    records = [(fake.bs().capitalize(), random.choice(loc_ids)) for _ in range(n)]
    execute_values(
        cur,
        "INSERT INTO departments (dept_name, location_id) VALUES %s",
        records
    )
    conn.commit()

def insert_employees(conn, n=1000):
    cur = conn.cursor()
    cur.execute("SELECT dept_id FROM departments")
    dept_ids = [row[0] for row in cur.fetchall()]
    records = []
    for i in range(1, n+1):
        dept = random.choice(dept_ids)
        salary = random.randint(50_000, 150_000)
        m_id = None if i % 10 == 1 else random.randint(1, i-1)
        hire = date.today() - timedelta(days=random.randint(30, 2000))
        records.append((fake.name(), dept, salary, m_id, hire))
    execute_values(
        cur,
        "INSERT INTO employees (name, dept_id, salary, manager_id, hire_date) VALUES %s",
        records
    )
    conn.commit()

def insert_projects(conn, n=1000):
    cur = conn.cursor()
    cur.execute("SELECT dept_id FROM departments")
    dept_ids = [row[0] for row in cur.fetchall()]
    records = []
    base = date.today()
    for _ in range(n):
        start = base - timedelta(days=random.randint(0, 365))
        end = start + timedelta(days=random.randint(30, 180))
        records.append((fake.catch_phrase(), start, end, random.choice(dept_ids)))
    execute_values(
        cur,
        "INSERT INTO projects (proj_name, start_date, end_date, dept_id) VALUES %s",
        records
    )
    conn.commit()

def insert_employee_projects(conn, n=1000):
    cur = conn.cursor()
    cur.execute("SELECT emp_id FROM employees")
    emps = [r[0] for r in cur.fetchall()]
    cur.execute("SELECT proj_id FROM projects")
    projs = [r[0] for r in cur.fetchall()]
    records = []
    for _ in range(n):
        e = random.choice(emps)
        p = random.choice(projs)
        assigned = date.today() - timedelta(days=random.randint(0, 200))
        hrs = random.randint(5, 40)
        records.append((e, p, assigned, hrs))
    execute_values(
        cur,
        """
        INSERT INTO employee_projects (emp_id, proj_id, assigned_date, hours_weekly)
        VALUES %s ON CONFLICT DO NOTHING
        """,
        records
    )
    conn.commit()
    
    
    
    
    


    
    
    