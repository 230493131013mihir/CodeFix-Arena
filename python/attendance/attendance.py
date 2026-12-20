def attendance_percentage(attended, total):
    return (attended // total) * 100  # Intentional bug: floor division; also no zero check.

if __name__ == "__main__":
    print("Attendance:", attendance_percentage(18, 20), "%")
