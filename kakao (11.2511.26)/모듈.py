
import streamlit as st
import sqlite3 as db


def 데이터베이스준비():
    global db저장소
    db저장소 = db.connect("kakao.db")
    마우스 = db저장소.cursor()

테이블정보 = {
    "members" :["컬럼","컬럼"]

}
def 저장(정보):
    pass
    