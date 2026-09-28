PROJECT_KNOWLEDGE = {
    "project_name": "SoftPro AI Analytics Suite",

    "description": (
        "An AI-powered educational analytics platform with four machine learning "
        "modules: Course Recommendation, Business Forecast, Student Performance, "
        "and Language vs Placement."
    ),

    "modules": {
        "course_recommendation": {
            "name": "Course Recommendation",
            "model": "Random Forest Classifier",
            "purpose": (
                "Recommends the top subjects based on Branch, College, Course, and Year."
            ),
            "inputs": ["Branch", "College", "Course", "Year"],
            "output": "Top 3 recommended subjects with confidence probabilities.",
        },

        "business_forecast": {
            "name": "Business Forecast",
            "model": "Linear Regression",
            "purpose": (
                "Forecasts monthly student enrollment/business trends using historical data."
            ),
            "inputs": ["Technology", "College", "Location"],
            "output": "Monthly enrollment forecast, average forecast, and peak month.",
        },

        "student_performance": {
            "name": "Student Performance",
            "model": "Random Forest Classifier",
            "purpose": "Predicts a student's performance grade.",
            "inputs": [
                "Technology",
                "Welcome_test",
                "Presentation",
                "Mini_projects",
                "Hrskills",
                "Project_presentation",
                "Project_submission",
                "Attendance",
                "Discipline",
            ],
            "output": "Predicted student grade.",
        },

        "language_placement": {
            "name": "Language vs Placement",
            "model": "Decision Tree Regressor",
            "purpose": (
                "Estimates placement package based on programming languages known by a student."
            ),
            "inputs": ["Known_Languages"],
            "output": "Predicted Package_LPA.",
        },
    },
}