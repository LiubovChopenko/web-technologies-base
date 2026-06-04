from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base 

# 3. Зв'язок "Багато до багатьох" (Many-to-Many): Student <-> Course
association_table = Table(
    'student_course',
    Base.metadata,
    Column('student_id', Integer, ForeignKey('students.id', ondelete="CASCADE")),
    Column('course_id', Integer, ForeignKey('courses.id', ondelete="CASCADE"))
)


# 1. Зв'язок "Один до одного" (One-to-One): User <-> Profile
class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    
    # relationship не створює колонку в БД, це інструмент SQLAlchemy.
    # uselist=False каже, що у юзера може бути лише ОДИН профіль (One-to-One)
    profile = relationship("Profile", back_populates="user", uselist=False)
    
    # Один користувач може мати список багатьох постів (One-to-Many)
    posts = relationship("Post", back_populates="author")


class Profile(Base):
    __tablename__ = 'profiles'
    
    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String)
    user_id = Column(Integer, ForeignKey('users.id', ondelete="CASCADE"))
    
    user = relationship("User", back_populates="profile")


# 2. Зв'язок "Багато до одного" (Many-to-One): Post -> User
class Post(Base):
    __tablename__ = 'posts'
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(String)
    user_id = Column(Integer, ForeignKey('users.id', ondelete="CASCADE"))
    
    # Дозволяє написати post.author і отримати об'єкт User
    author = relationship("User", back_populates="posts")


# Продовження 3: Моделі Student та Course (Many-to-Many)
class Student(Base):
    __tablename__ = 'students'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    
    # Вказуємо secondary=association_table, щоб SQLAlchemy сам керував проміжною таблицею
    courses = relationship("Course", secondary=association_table, back_populates="students")


class Course(Base):
    __tablename__ = 'courses'
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    
    students = relationship("Student", secondary=association_table, back_populates="courses")