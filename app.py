from datetime import date
from flask import Flask 
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import Date, String, ForeignKey, Float

app = Flask(__name__) #Instatiating our Flask app

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db' #Connecting a sqlite db to our flask app


#Create a base class for our models
class Base(DeclarativeBase):
    pass
    #could add your own config


#Instatiate your SQLAlchemy database:

db = SQLAlchemy(model_class = Base)

#Initialize my extension onto my Flask app

db.init_app(app) #adding the db to the app.


class Customers(Base):
    __tablename__ = 'customers' #lowercase plural form of resource

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    last_name: Mapped[str] = mapped_column(String(80), nullable=False)
    email: Mapped[str] = mapped_column(String(360), unique=True, nullable=False)
    phone: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    address: Mapped[str] = mapped_column(String(500), nullable=True)

    service_tickets: Mapped[list['Service_tickets']]= relationship('Service_tickets', back_populates='customers')
class Service_tickets(Base):
    __tablename__='service_tickets'

    id: Mapped[int] = mapped_column(primary_key=True)
    customer_id: Mapped[int] = mapped_column(secondary_key=True, unique=True, nullable=False) 
    service_desc: Mapped[str] = mapped_column(str(120), nullable=False)
    price: Mapped[float] = mapped_column(float(30), nullable=False)
    VIN: Mapped[str] = mapped_column(str(30), unique=True, nullable=False)
    service_date: Mapped[str]= mapped_column(str(40), nullable=False)

    customers: Mapped['Customers']= relationship('Customers', back_populates='Service_tickets')


class Ticket_mechanics(Base):
    __tablename__ = 'ticket_mechanics'

    ticket_id: Mapped[int] = mapped_column()
    mechanic_id: Mapped[int] = mapped_column()



class Mechanics(Base):
    __tablename__ = 'mechanics'
    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    last_name: Mapped[str] = mapped_column(String(80), nullable=False)
    email: Mapped[str] = mapped_column(String(360), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(str(40), nullable=False)
    salary: Mapped[float] = mapped_column(float(40), nullable=False)
    address: Mapped[str] = mapped_column(String(500), nullable=True)


    service_tickets: Mapped[list['Service_tickets']]= relationship('Service_tickets', back_populates='mechanics')



with app.app_context():
    db.create_all() #Creating our database tables


app.run()