import streamlit as st
import pandas as pd


# Page Configuration


st.set_page_config(
    page_title="School Management Dashboard",
    page_icon="🏫",
    layout="wide"
)

st.title("🏫 School Management Dashboard")


# File Upload


uploaded_file = st.file_uploader(
    "Upload Student File",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)

    elif uploaded_file.name.endswith(".xlsx"):
        df = pd.read_excel(uploaded_file)

    # Editable Student Records
    

    st.subheader("📋 Student Records")

    edited_df = st.data_editor(
        df,
        use_container_width=True,
        num_rows="dynamic"
    )

   
    # Calculate Average

    edited_df["Average"] = (
        edited_df["Math"] +
        edited_df["Science"] +
        edited_df["English"]
    ) / 3

    
    # Status Calculation

    edited_df["Status"] = edited_df.apply(
        lambda row:
        "FAIL"
        if (
            row["Math"] < 40 or
            row["Science"] < 40 or
            row["English"] < 40
        )
        else "PASS",
        axis=1
    )

    
    # Grade Calculation

    def calculate_grade(row):

        if row["Status"] == "FAIL":
            return "FAIL"

        avg = row["Average"]

        if avg >= 90:
            return "A+"
        elif avg >= 80:
            return "A"
        elif avg >= 70:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 50:
            return "D"
        else:
            return "FAIL"

    edited_df["Grade"] = edited_df.apply(
        calculate_grade,
        axis=1
    )

  
    # Ranking

    ranked_df = edited_df.sort_values(
        by="Average",
        ascending=False
    ).reset_index(drop=True)

    ranked_df["Rank"] = ranked_df.index + 1

   
    # Top Performer

    passed_students = ranked_df[
    ranked_df["Status"] == "PASS"
]

    topper = passed_students.iloc[0]

    st.success(
        f"🏆 Top Performer: {topper['Name']} | Grade: {topper['Grade']} | Average: {topper['Average']:.2f}"
    )

    
    # Rankings Table

    st.subheader("🥇 Student Rankings")

    st.dataframe(
        ranked_df[
            [
                "Rank",
                "Name",
                "Math",
                "Science",
                "English",
                "Attendance",
                "Average",
                "Grade",
                "Status"
            ]
        ],
        use_container_width=True
    )

    
    # Failed Students

    st.subheader("❌ Failed Students")

    failed_students = ranked_df[
        ranked_df["Status"] == "FAIL"
    ]

    if len(failed_students) > 0:

        st.error(
            f"failed {len(failed_students)}"
        )

        st.dataframe(
            failed_students[
                [
                    "Name",
                    "Math",
                    "Science",
                    "English",
                    "Grade"
                ]
            ],
            use_container_width=True
        )

    else:
        st.success("No failed students")

    
    # Low Attendance Students

    st.subheader("⚠️ Low Attendance Students")

    low_attendance = ranked_df[
        ranked_df["Attendance"] < 75
    ]

    if len(low_attendance) > 0:

        st.warning(
            "Students with attendance below 75%"
        )

        st.dataframe(
            low_attendance[
                [
                    "Name",
                    "Attendance"
                ]
            ],
            use_container_width=True
        )

    else:
        st.success(
            "All students have good attendance"
        )

    # Download Report
    

    st.subheader("⬇️ Download Updated Report")

    csv = ranked_df.to_csv(index=False)

    st.download_button(
        label="Download CSV Report",
        data=csv,
        file_name="student_report.csv",
        mime="text/csv"
    )