
def convert_minutes(total_minutes):
    hours = total_minutes // 60
    minutes = total_minutes % 60

    hr_text = f"{hours} hr" if hours == 1 else f"{hours} hrs"
    min_text = f"{minutes} minutes"

    return f"{hr_text} {min_text}"


if __name__ == "__main__":
    minutes_input = int(input("Enter number of minutes: "))
    result = convert_minutes(minutes_input)
    print(result)
