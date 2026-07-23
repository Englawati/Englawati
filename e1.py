import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="Student Management System", page_icon="🎓")

# ---------------- Database Connection ----------------
conn = sqlite3.connect("students.db", check_same_thread=False)
cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT,
    marks INTEGER
)
""")
conn.commit()


st.title("🎓 Student Management System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Student", "View Students", "Search Student", "Update Student", "Delete Student"]
)


# ---------------- Add Student ----------------
if menu == "Add Student":

    st.header("Add Student")

    sid = st.text_input("Student ID")
    name = st.text_input("Name")
    age = st.number_input("Age", 1, 100, 18)
    course = st.text_input("Course")
    marks = st.number_input("Marks", 0, 100)

    if st.button("Add Student"):

        try:
            cursor.execute(
                "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
                (sid, name, age, course, marks)
            )
            conn.commit()
            st.success("Student added successfully!")

        except:
            st.error("Student ID already exists!")


# ---------------- View Students ----------------
elif menu == "View Students":

    st.header("Student Records")

    data = pd.read_sql(
        "SELECT * FROM students",
        conn
    )

    if not data.empty:
        st.dataframe(data, use_container_width=True)
    else:
        st.info("No records found.")


# ---------------- Search Student ----------------
elif menu == "Search Student":

    st.header("Search Student")

    sid = st.text_input("Enter Student ID")

    if st.button("Search"):

        data = pd.read_sql(
            "SELECT * FROM students WHERE id=?",
            conn,
            params=(sid,)
        )

        if not data.empty:
            st.success("Student Found")
            st.write(data)
        else:
            st.error("Student not found.")


# ---------------- Update Student ----------------
elif menu == "Update Student":

    st.header("Update Student")

    sid = st.text_input("Enter Student ID")

    student = pd.read_sql(
        "SELECT * FROM students WHERE id=?",
        conn,
        params=(sid,)
    )

    if not student.empty:

        name = st.text_input("Name", student.iloc[0]["name"])
        age = st.number_input(
            "Age",
            1,
            100,
            int(student.iloc[0]["age"])
        )
        course = st.text_input(
            "Course",
            student.iloc[0]["course"]
        )
        marks = st.number_input(
            "Marks",
            0,
            100,
            int(student.iloc[0]["marks"])
        )

        if st.button("Update"):

            cursor.execute("""
            UPDATE students
            SET name=?, age=?, course=?, marks=?
            WHERE id=?
            """,
            (name, age, course, marks, sid))

            conn.commit()

            st.success("Student updated successfully!")

    elif sid:
        st.error("Student not found.")


# ---------------- Delete Student ----------------
elif menu == "Delete Student":

    st.header("Delete Student")

    sid = st.text_input("Enter Student ID")

    if st.button("Delete"):

        cursor.execute(
            "DELETE FROM students WHERE id=?",
            (sid,)
        )

        conn.commit()

        if cursor.rowcount > 0:
            st.success("Student deleted successfully!")
        else:
            st.error("Student not found.")


conn.close()






