# Logic Code

def calculate_student_grade(physics, math, english, computer):
  max_degree = 400

  # Validate that each subject degree is not negative
  if physics < 0 or math < 0 or english < 0 or computer < 0:
    return {"error": "Invalid Input! No subject degree should be negative!"}

  # Validate that each subject degree is between 0 and 100
  if physics > 100 or math > 100 or english > 100 or computer > 100:
    return {"error": "Invalid Input! Each subject degree should be between 0 and 100!"}

  final_degree = physics + math + english + computer

  if final_degree > max_degree:
    return {"error": f"Invalid Input! The total degree should not exceed {max_degree}!"}

  if final_degree < 0:
    return {"error": "Invalid Input! The total degree should not be negative!"}

  percentage = 100 * (final_degree / max_degree)
  int_percentage = int(percentage)

  if percentage >= 90:
    grade = "Excellent With A+ \nCongratulations!"
  elif percentage >= 70:
    grade = "Very Good With A "
  elif percentage >= 50:
    grade = "Good"
  else:
    grade = "Fail With F"

  # Validate that the final degree is not negative

  return {
      "error": None,
      "final_degree": final_degree,
      "max_degree": max_degree,
      "percentage": int_percentage,
      "grade": grade,
  }