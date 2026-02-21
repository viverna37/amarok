from sqlalchemy import Column, Integer, String, DateTime, BigInteger, Text, Boolean, Float, Date
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

# Создаем базовый класс для декларативных моделей
Base = declarative_base()


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, unique=True)
    username = Column(Text)
    full_name = Column(Text)
    number_phone = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class Referral(Base):
    __tablename__ = 'referrals'

    id = Column(Integer, primary_key=True)
    referrer_id = Column(BigInteger)  # user_id из таблицы User
    referred_id = Column(BigInteger)  # user_id приглашённого
    created_at = Column(DateTime, default=datetime.utcnow)

class UserBalance(Base):
    __tablename__ = 'user_balance'
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, unique=True)
    balance = Column(Integer, default=0)

class Utm(Base):
    __tablename__ = 'utms'
    id = Column(Integer, primary_key=True)
    statistics = Column(Integer, default=0)
    name = Column(Text)

class UserLogs(Base):
    __tablename__ = 'user_logs'
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger)
    user_name = Column(Text)
    action = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
