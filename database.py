from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base


#DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/studentmanagementsystemdb"
DATABASE_URL ="postgresql+psycopg2://student_management_db_avl5_user:kCRV6ySqUdtPKKJxGbmSTdAPi7t0p5y3@dpg-dcce21lbedkc73dsglag-a.oregon-postgres.render.com/student_management_db_avl5"
engine = create_engine(DATABASE_URL)
sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base=declarative_base()