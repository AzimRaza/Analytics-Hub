from assistant.knowledge_base import PROJECT_KNOWLEDGE


def get_project_context():
    """Return the project knowledge used by the AI assistant."""
    return PROJECT_KNOWLEDGE


def answer_project_question(question, context=None):
    """Answer questions using project knowledge and prediction context."""

    question_lower = question.lower()

    # If prediction context is available
    if context:
        module = context.get("module")
        inputs = context.get("inputs", {})
        result = context.get("result")

        if module == "Course Recommendation":

            if "model" in question_lower:
                return (
                    "The Course Recommendation module uses "
                    "a Random Forest Classifier."
                )           

            if "recommend" in question_lower or "prediction" in question_lower:
                recommendations = ", ".join(
                    item["subject"] for item in result
                )

                return (
                    f"For your selected profile "
                    f"({inputs['Branch']}, {inputs['College']}, "
                    f"{inputs['Course']}, {inputs['Year']}), "
                    f"the model recommended: {recommendations}."
                )

            if "confidence" in question_lower:
                details = []

                for item in result:
                    details.append(
                        f"{item['subject']}: "
                        f"{item['confidence'] * 100:.1f}%"
                    )

                return "The recommendation confidence values are: " + ", ".join(details) + "."

            if "input" in question_lower or "profile" in question_lower:
                return (
                    f"The prediction was generated using Branch = {inputs['Branch']}, "
                    f"College = {inputs['College']}, "
                    f"Course = {inputs['Course']}, "
                    f"and Year = {inputs['Year']}."
                )
        
        if module == "Student Performance":

            if "model" in question_lower:
                return (
                    "The Student Performance module uses "
                    "a Random Forest Classifier."
                )

            if (
                "input" in question_lower
                or "inputs" in question_lower
                or "profile" in question_lower
                or "used" in question_lower
                or "data" in question_lower
                ):
                return (
                    f"The prediction used Technology = {inputs['Technology']}, "
                    f"Welcome Test = {inputs['Welcome_test']}, "
                    f"Presentation = {inputs['Presentation']}, "
                    f"Mini Projects = {inputs['Mini_projects']}, "
                    f"HR Skills = {inputs['Hrskills']}, "
                    f"Project Presentation = {inputs['Project_presentation']}, "
                    f"Project Submission = {inputs['Project_submission']}, "
                    f"Attendance = {inputs['Attendance']}, "
                    f"and Discipline = {inputs['Discipline']}."
                )

            if "grade" in question_lower or "prediction" in question_lower:
                return (
                    f"The predicted grade for your Student Performance "
                    f"profile is {result['predicted_grade']}."
                )
        
        if module == "Business Forecast":

            if (
                "filter" in question_lower
                or "technology" in question_lower
                or "college" in question_lower
                or "location" in question_lower
            ):
                return (
                    f"The forecast was generated for Technology = "
                    f"{inputs['Technology']}, "
                    f"College = {inputs['College']}, "
                    f"and Location = {inputs['Location']}."
                )

            if "total" in question_lower:
                return (
                    f"The total predicted enrollments are "
                    f"{result['total']}."
                )

            if "average" in question_lower or "avg" in question_lower:
                return (
                    f"The average predicted enrollments are "
                    f"{result['average']}."
                )

            if "peak" in question_lower or "highest" in question_lower:
                return (
                    f"The peak predicted enrollment is "
                    f"{result['peak']}."
                )
            
            if "model" in question_lower:
                return (
                    "The Business Forecast module uses "
                    "Linear Regression to forecast monthly enrollment trends."
                )
            
        if module == "Language vs Placement":

            if "model" in question_lower:
                return (
                    "The Language vs Placement module uses "
                    "a Decision Tree Regressor to estimate the salary package."
                )

            if (
                "language" in question_lower
                or "languages" in question_lower
                or "skill" in question_lower
                or "skills" in question_lower
                or "input" in question_lower
            ):
                return (
                    f"The selected programming languages are: "
                    f"{', '.join(inputs['Known_Languages'])}."
                )

            if (
                "package" in question_lower
                or "salary" in question_lower
                or "placement" in question_lower
                or "prediction" in question_lower
            ):
                return (
                    f"The predicted salary package is "
                    f"{result['predicted_package']} LPA."
                )



    # General project questions
    modules = PROJECT_KNOWLEDGE["modules"]

    if "course" in question_lower and "model" in question_lower:
        return (
            "The Course Recommendation module uses a "
            "Random Forest Classifier."
        )

    if "business" in question_lower and "model" in question_lower:
        return (
            "The Business Forecast module uses Linear Regression "
            "to forecast monthly enrollment trends."
        )

    if "student" in question_lower and "model" in question_lower:
        return (
            "The Student Performance module uses a Random Forest "
            "Classifier to predict the student's performance grade."
        )

    if "language" in question_lower and "model" in question_lower:
        return (
            "The Language vs Placement module uses a Decision Tree "
            "Regressor to estimate Package_LPA."
        )

    if "module" in question_lower or "modules" in question_lower:
        return (
            "The Analytics Hub contains four modules: "
            "Course Recommendation, Business Forecast, "
            "Student Performance, and Language vs Placement."
        )

    if "project" in question_lower or "analytics hub" in question_lower:
        return PROJECT_KNOWLEDGE["description"]

    return (
        "I currently know about the four Analytics Hub modules: "
        "Course Recommendation, Business Forecast, Student Performance, "
        "and Language vs Placement."
    )