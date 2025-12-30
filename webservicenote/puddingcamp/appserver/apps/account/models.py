#SQLModel 라이브러리를 사용한 데이터베이스 table구조(스키마)를 정의하기 위한 준비단계
from datetime import datetime#날짜와 시간 데이터를 처리하기 위한 모듈
from sqlmodel import SQLModel, Field#SQLModel:데이터베이스 table의 설계도 역할을 하는 클래스 , Field:각 컬럼의 세부 설정(기본값,기본키여부,제약조건등)을 정의할 때 사용용
from pydantic import EmailStr
from sqlalchemy import UniqueConstraint

class User(SQLModel, table=True):
    __tablename__ = "users"
    __table_args__ = (UniqueConstraint("email",name="uq_email"),)
    id: int = Field(default=None, primary_key=True)
    username: str = Field(unique=True,max_length=40,description="사용자 계정 ID")
    email: EmailStr = Field(max_length=128,description="사용자 이메일")
    display_name: str = Field(max_length=40,description="사용자 표시 이름")
    password: str = Field(max_length=128,description="사용자 비밀번호")
    is_host: bool = Field(default=False,description="사용자가 호스트인지 여부")
    created_at: datetime
    updated_at: datetime