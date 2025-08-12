from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)

    profile:Mapped['Profile'] = relationship('Profile', uselist=False, back_populates='user')
    posts: Mapped[list['Post']]= relationship('Post', back_populates='author')
    stories: Mapped[list['Story']]= relationship('Story', back_populates='author')


    # def serialize(self):
    #     return {
    #         "id": self.id,
    #         "email": self.email,
    #         # do not serialize the password, its a security breach
    #     }
    
class Profile(db.Model):
    __tablename__ = 'profiles'
    id: Mapped[int] = mapped_column(primary_key=True)
    biography: Mapped[str] = mapped_column(String(150))
    avatar: Mapped[str] = mapped_column(String(150))
    author_id:Mapped[int] = mapped_column(db.ForeignKey('users.id'))

    #realcionado a usuario 
    user: Mapped[User] = relationship("User", back_populates="profile")


class Post(db.Model):
    __tablename__ = 'posts'
    id: Mapped[int] = mapped_column(primary_key=True)
    description: Mapped[str]= mapped_column(db.Text)
    photo: Mapped[str] = mapped_column(String(150))
    date_of_publish: Mapped[datetime] = mapped_column(db.DateTime, default=datetime)
    author_id:Mapped[int] = mapped_column(db.ForeignKey('users.id'))

    #relacionado a usuario 
    user: Mapped[User] = relationship("User", back_populates="posts")

class Story(db.Model):
    __tablename__ = 'stories'
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]= mapped_column(String(150))
    photo_or_video: Mapped[str] = mapped_column(String(150))
    date_of_publish: Mapped[datetime] = mapped_column(db.DateTime, default=datetime.timezone.utc)
    author_id:Mapped[int] = mapped_column(db.ForeignKey('users.id'))

    user: Mapped[User] = relationship("User", back_populates="stories")

