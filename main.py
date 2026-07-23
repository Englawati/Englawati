
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Management System", page_icon="🎓")

# Initialize session state
if "students" not in st.session_state:
    st.session_state.students = []

st.title("🎓 Student Management System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Student", "View Students", "Search Student", "Update Student", "Delete Student"]
)

# ------------------- Add Student -------------------
if menu == "Add Student":
    st.header("Add Student")

    sid = st.text_input("Student ID")
    name = st.text_input("Name")
    age = st.number_input("Age", 1, 100, 18)
    course = st.text_input("Course")
    marks = st.number_input("Marks", 0, 100)

    if st.button("Add Student"):
        student = {
            "ID": sid,
            "Name": name,
            "Age": age,
            "Course": course,
            "Marks": marks
        }
        st.session_state.students.append(student)
        st.success("Student added successfully!")

# ------------------- View Students -------------------
elif menu == "View Students":
    st.header("Student Records")

    if st.session_state.students:
        df = pd.DataFrame(st.session_state.students)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No student records found.")

# ------------------- Search Student -------------------
elif menu == "Search Student":
    st.header("Search Student")

    search_id = st.text_input("Enter Student ID")

    if st.button("Search"):
        found = False

        for student in st.session_state.students:
            if student["ID"] == search_id:
                st.success("Student Found")
                st.write(student)
                found = True
                break

        if not found:
            st.error("Student not found.")

# ------------------- Update Student -------------------
elif menu == "Update Student":
    st.header("Update Student")

    update_id = st.text_input("Student ID")

    student = None
    for s in st.session_state.students:
        if s["ID"] == update_id:
            student = s
            break

    if student:
        new_name = st.text_input("Name", student["Name"])
        new_age = st.number_input("Age", 1, 100, int(student["Age"]))
        new_course = st.text_input("Course", student["Course"])
        new_marks = st.number_input("Marks", 0, 100, int(student["Marks"]))

        if st.button("Update"):
            student["Name"] = new_name
            student["Age"] = new_age
            student["Course"] = new_course
            student["Marks"] = new_marks
            st.success("Student updated successfully!")
    elif update_id:
        st.error("Student not found.")

# ------------------- Delete Student -------------------
elif menu == "Delete Student":
    st.header("Delete Student")

    delete_id = st.text_input("Student ID")

    if st.button("Delete"):
        for student in st.session_state.students:
            if student["ID"] == delete_id:
                st.session_state.students.remove(student)
                st.success("Student deleted successfully!")
                break
        else:
            st.error("Student not found.")
